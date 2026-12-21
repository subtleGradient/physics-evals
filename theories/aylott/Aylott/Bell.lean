/-
The Bell and GHZ observables, from the medium (C1, C2, C4, C5) and the apparatus (A1, A2).  Every number is
an exact arc integral of the Lambert density, by the chain; no closed formula for a correlation is typed.
-/
import Lean.Data.Json
import Aylott.Medium
import Aylott.Apparatus
open Lean

namespace Aylott.Bell
open Aylott

/-- What a handler gives back: outputs, optional sigma, and the count of numbers fitted to the calibration. -/
structure Reply where
  outputs : Json
  sigma : Option Json := none
  fitted : Nat := 0

/-- A float as an exact decimal (every binary float is a finite decimal), so that nothing is rounded on the
way out: x = m 2^-p with m an integer, = m 5^p / 10^p. -/
def floatJson (x : Float) : Json := Id.run do
  if x.isNaN || x.isInf then return Json.null
  let mut m := x.abs
  let mut p : Nat := 0
  while m != m.floor do
    m := m * 2
    p := p + 1
  if m.toUInt64.toFloat != m then
    return match JsonNumber.fromFloat? x with
      | .inr value => Json.num value
      | .inl _ => Json.null
  let n : Int := (m.toUInt64.toNat * 5 ^ p : Nat)
  return Json.num ⟨if x < 0 then -n else n, p⟩

def floatsJson (xs : Array Float) : Json := Json.arr (xs.map floatJson)

def number (object : Json) (key : String) : Except String Float := do
  pure (← (← object.getObjVal? key).getNum?).toFloat

def numbers (object : Json) (key : String) : Except String (Array Float) := do
  let items ← (← object.getObjVal? key).getArr?
  items.mapM fun item => do pure (← item.getNum?).toFloat

def text (object : Json) (key : String) : Except String String := object.getObjValAs? String key

/-- One degree of an analyser, in radians. -/
def degree : Float := pi / (2 * 90)

/-- C1: an analyser angle in spin space is a director at half that angle; a polarizer's is the director. -/
def directorPerAngle (inputs : Json) : Except String Float := do
  match ← text inputs "particle" with
  | "spin-1/2" => pure 0.5
  | "photon-polarization" => pure 1
  | other => throw s!"no medium for particle {other}"

def stringOf (inputs : Json) : Except String StringKind := do
  match ← text inputs "state" with
  | "psi_minus" => pure .psiMinus
  | "psi_plus" => pure .psiPlus
  | other => throw s!"no string for state {other}"

/-! ## bell.correlations (Munich, Delft) -/

/-- E = V chain(a_i, b_j + eta) in the eval's order, its derivatives in V and in eta (per analyser degree). -/
def correlators (inputs : Json) (v eta : Float) : Except String (Array (Float × Float × Float)) := do
  let kind ← stringOf inputs
  let factor ← directorPerAngle inputs
  let alice ← numbers inputs "alice_angles_deg"
  let bob ← numbers inputs "bob_angles_deg"
  let toPhase (deg : Float) := 2 * factor * deg * degree
  pure <| alice.flatMap fun a => bob.map fun b =>
    let g := stringCircle kind (toPhase a) (toPhase (b + eta))
    (v * g.e, g.e, v * g.dB * 2 * factor * degree)

/-- A1 fitted to the calibration: a profile over eta (V enters linearly, in closed form), then LM on (V, eta). -/
def fitIntact (cal : Json) : Except String (Float × Float × Array (Array Float)) := do
  let inputs ← cal.getObjVal? "inputs"
  let y ← numbers (← cal.getObjVal? "targets") "correlators"
  let w := (← numbers (← cal.getObjVal? "sigma") "correlators").map fun s => 1 / (s * s)
  let mut best : Float × Float × Float := (0, 0, 0)
  let mut first := true
  for i in [0:4 * 90] do
    let eta := i.toFloat - 2 * 90
    let rows := (← correlators inputs 1 eta).map (·.2.1)
    let num := (List.range y.size).foldl (fun acc j => acc + w[j]! * y[j]! * rows[j]!) 0
    let den := (List.range y.size).foldl (fun acc j => acc + w[j]! * rows[j]! * rows[j]!) 0
    let v := clamp 0 1 (num / den)
    let cost := weightedCost w y (rows.map (v * ·))
    if first || cost < best.1 then
      best := (cost, v, eta)
      first := false
  let model : Model := fun x =>
    match correlators inputs x[0]! x[1]! with
    | .ok rows => (rows.map (·.1), rows.map fun r => #[r.2.1, r.2.2])
    | .error _ => (#[], #[])
  let x := levenbergMarquardt model w y #[best.2.1, best.2.2] #[0, -1/0] #[1, 1/0] 50 0 0
  let cov := inverse (normal w (model x).2 2)
  pure (x[0]!, x[1]!, cov)

def correlations (inputs request : Json) : Except String Reply := do
  match request.getObjVal? "calibration" with
  | .ok cal =>
    if cal.isNull then
      pure { outputs := Json.mkObj [("correlators", floatsJson ((← correlators inputs 1 0).map (·.1)))] }
    else
      let (v, eta, cov) ← fitIntact cal
      let rows ← correlators inputs v eta
      let sigma := predictionSigma cov (rows.map fun r => #[r.2.1, r.2.2])
      pure { outputs := Json.mkObj [("correlators", floatsJson (rows.map (·.1)))]
             sigma := Json.mkObj [("correlators", floatsJson sigma)], fitted := 2 }
  | .error _ =>
    pure { outputs := Json.mkObj [("correlators", floatsJson ((← correlators inputs 1 0).map (·.1)))] }

/-! ## bell.correlation_scan (Innsbruck): station 1 turned by a voltage -/

def pairs : Array (Nat × Nat) := #[(0, 0), (0, 1), (1, 0), (1, 1)]

def pairName (p : Nat × Nat) : String := s!"e_{p.1}{p.2}"

/-- E_ij(U) = c g_i h_j chain(2(u_i + k U), 2 w_j), w_0 = 0, for x = (k, u0, u1, w1, c, gx, gy) (A1 for a
scan: one intact fraction times one hold factor per analyser), with the analytic Jacobian. -/
def scan (kind : StringKind) (factor : Float) (voltage : Array Float) (x : Array Float) :
    Array Float × Array (Array Float) := Id.run do
  let (k, u0, u1, w1, c, gx, gy) := (x[0]!, x[1]!, x[2]!, x[3]!, x[4]!, x[5]!, x[6]!)
  let mut f : Array Float := #[]
  let mut jac : Array (Array Float) := #[]
  for (i, j) in pairs do
    let u := if i == 0 then u0 else u1
    let w := if j == 0 then 0 else w1
    let con := c * (if i == 1 then gx else 1) * (if j == 1 then gy else 1)
    for volt in voltage do
      let g := stringCircle kind (2 * factor * (u + k * volt)) (2 * factor * w)
      f := f.push (con * g.e)
      let dA := con * g.dA * 2 * factor
      jac := jac.push #[dA * volt, if i == 0 then dA else 0, if i == 1 then dA else 0,
        if j == 1 then con * g.dB * 2 * factor else 0, con / c * g.e,
        if i == 1 then con / gx * g.e else 0, if j == 1 then con / gy * g.e else 0]
  return (f, jac)

def correlationScan (inputs request : Json) : Except String Reply := do
  let kind ← stringOf inputs
  let factor ← directorPerAngle inputs
  let cal ← match request.getObjVal? "calibration" with
    | .ok c => if c.isNull then throw "no calibration rows" else pure c
    | .error _ => throw ("the turn per volt and the analysers' zero-bias orientations are the apparatus's; " ++
        "without the calibration rows there is nothing to compute")
  let voltage ← numbers (← cal.getObjVal? "inputs") "bias_voltage_v"
  let targets ← cal.getObjVal? "targets"
  let errors ← cal.getObjVal? "sigma"
  let y ← pairs.flatMapM fun p => numbers targets (pairName p)
  let w := (← pairs.flatMapM fun p => numbers errors (pairName p)).map fun s => 1 / (s * s)
  let span := voltage.foldl max (-1/0) - voltage.foldl min (1/0)
  let quarter := pi / (2 * factor)
  let model : Model := scan kind factor voltage
  let mut best : Array Float := #[]
  let mut bestCost : Float := 1/0
  for turn in [1:3 * 4 + 1] do
    for step in [0:8] do
      let u0 := step.toFloat * quarter / 2
      for du in [quarter, -quarter] do
        for w1 in [quarter, -quarter] do
          let x := #[turn.toFloat / 4 * 2 * pi / (factor * span), u0, u0 + du, w1, 0.9, 1, 1]
          let cost := weightedCost w y (model x).1
          if cost < bestCost then
            best := x
            bestCost := cost
  let x := levenbergMarquardt model w y best #[-1/0, -1/0, -1/0, -1/0, 0, 0, 0] #[1/0, 1/0, 1/0, 1/0, 1, 2, 2]
    200 1e-9 1e-10
  let asked ← numbers inputs "bias_voltage_v"
  let curves := (scan kind factor asked x).1
  let n := asked.size
  let fields := (List.range 4).map fun p =>
    (pairName pairs[p]!, floatsJson (curves.extract (p * n) (p * n + n)))
  pure { outputs := Json.mkObj fields, fitted := 7 }

/-! ## bell.ch_ratio (NIST): a stretched string, lossy detectors -/

/-- The port a polarizer at t degrees from the vertical passes, and the one it blocks. -/
def polarizer (t : Float) : Ports :=
  { along := Phasor.director (pi / 2 - t * degree), across := Phasor.director (-t * degree) }

def chRatio (inputs : Json) (effA effB bgA bgB : Float) : Except String Float := do
  let pats := stretched (← number inputs "amplitude_hh") (← number inputs "amplitude_vv")
  let v ← number inputs "visibility"
  let alice ← numbers inputs "alice_angles_deg"
  let bob ← numbers inputs "bob_angles_deg"
  let joint (x y : Float) : Joint :=
    let ports := #[polarizer x, polarizer y]
    let intact := chain pats ports
    let broken := endsAlone pats ports
    (List.range 4).toArray.map fun i => v * intact[i]! + ((1 : Float) - v) * broken[i]!
  -- index: bit 0 is Alice minus, bit 1 is Bob minus
  let pp (x y : Float) := (joint x y)[0]!
  let pa (x y : Float) := let j := joint x y; j[0]! + j[2]!
  let pb (x y : Float) := let j := joint x y; j[0]! + j[1]!
  let cc (x y : Float) := effA * effB * pp x y
  let c0 (x y : Float) := effA * (pa x y - effB * pp x y) + bgA
  let oc (x y : Float) := effB * (pb x y - effA * pp x y) + bgB
  let (a, a2, b, b2) := (alice[0]!, alice[1]!, bob[0]!, bob[1]!)
  pure (cc a b / (c0 a b2 + oc a2 b + cc a2 b2))

def chRatioReply (inputs : Json) : Except String Reply := do
  let effA ← number inputs "efficiency_alice"
  let effB ← number inputs "efficiency_bob"
  let bgA ← number inputs "background_alice_per_pair"
  let bgB ← number inputs "background_bob_per_pair"
  let de := (number inputs "efficiency_error").toOption.getD 0
  let rel := (number inputs "background_relative_error").toOption.getD 0
  let r ← chRatio inputs effA effB bgA bgB
  let variations := [← chRatio inputs (effA + de) effB bgA bgB, ← chRatio inputs effA (effB + de) bgA bgB,
    ← chRatio inputs effA effB (bgA * (1 + rel)) (bgB * (1 + rel))]
  let variance := variations.foldl (fun acc x => acc + (x - r) * (x - r)) 0
  pure { outputs := Json.mkObj [("ch_ratio", floatJson r)],
         sigma := Json.mkObj [("ch_ratio", floatJson (Float.sqrt variance))] }

/-! ## ghz.fourth_correlation: a junction of n legs -/

/-- The equatorial ports: x the linear diagonal pair, y the circular pair. -/
def equatorial (basis : Char) : Except String Ports :=
  let h := Complex.real invSqrt2
  match basis with
  | 'x' => pure { along := ⟨h, Complex.real invSqrt2⟩, across := ⟨h, Complex.real (-invSqrt2)⟩ }
  | 'y' => pure { along := ⟨h, ⟨0, invSqrt2⟩⟩, across := ⟨h, ⟨0, -invSqrt2⟩⟩ }
  | other => throw s!"no analyser {other}"

/-- "ghz<n>_<letters>": the junction whose legs move as the letters (h, v) or their complement. -/
def junctionOf (state : String) : Except String (Array Pattern) := do
  match state.splitOn "_" with
  | [head, letters] =>
    let n := (head.drop 3).toNat?
    if !head.startsWith "ghz" || n != some letters.length then throw s!"no junction for state {state}"
    let first ← letters.toList.toArray.mapM fun c =>
      match c with
      | 'h' => pure true
      | 'v' => pure false
      | _ => throw s!"no junction for state {state}"
    pure (junction first)
  | _ => throw s!"no junction for state {state}"

def junctionProduct (pats : Array Pattern) (bases : String) : Except String Float := do
  let ports ← bases.toList.toArray.mapM equatorial
  if ports.size != (pats[0]!).legs.size then throw s!"basis {bases} does not match the junction"
  pure (productMean (chain pats ports) ports.size)

def ghzFourth (inputs : Json) : Except String Reply := do
  if (← text inputs "convention") != "x-linear45-y-circular" then throw "no junction for this convention"
  let pats ← junctionOf (← text inputs "state")
  let given ← ((← text inputs "given_bases").splitOn ",").toArray.mapM (junctionProduct pats)
  let measured ← numbers inputs "given_correlations"
  let errors ← numbers inputs "given_errors"
  if given.any (fun g => Float.abs g < 0.5) then
    throw "a given product is not fixed by this junction: it says nothing about the intact fraction"
  let w := errors.map fun e => 1 / (e * e)
  let wsum := w.foldl (· + ·) 0
  let intact := (List.range w.size).foldl (fun acc i => acc + w[i]! * measured[i]! / given[i]!) 0 / wsum
  let asked ← junctionProduct pats (← text inputs "asked_basis")
  pure { outputs := Json.mkObj [("correlation", floatJson (intact * asked))],
         sigma := Json.mkObj [("correlation", floatJson (Float.abs asked / Float.sqrt wsum))] }

/-! ## Dispatch -/

def todo (observable : String) : String :=
  s!"{observable}: todo, as theories/aylott (its modules/todo.py says what would have to be written)"

def answer (observable : String) (inputs : Json) (request : Json) : Except String Reply :=
  match observable with
  | "bell.correlations" => correlations inputs request
  | "bell.ch_ratio" => chRatioReply inputs
  | "bell.correlation_scan" => correlationScan inputs request
  | "ghz.fourth_correlation" => ghzFourth inputs
  | "photon.pulsed_coincidence_ratio" | "photon.delayed_choice_interferometer"
  | "interference.higher_order_term" | "interference.talbot_lau_relative_contrast"
  | "contextuality.square_product" | "collapse.spontaneous_radiation_counts" => throw (todo observable)
  | _ => throw s!"{observable}: not claimed by this row"

end Aylott.Bell
