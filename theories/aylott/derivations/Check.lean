/-
Numerical checks of the laws that Float cannot prove (not run by the theory, not charged):
  (a) the circle form of a string equals the generic phasor chain (Psi-, Psi+), and its derivatives equal
      central differences;
  (b) every clamping order gives one joint law (spread between orders), for strings, the stretch, the junction;
  (c) no signalling: each end's singles do not move with the other ends' settings (1/2 for Psi+-, the junction;
      the stretch's own value for NIST);
  (d) the measure is normalized: every joint law sums to 1.
Run: lake build check && .lake/build/bin/check
-/
import Aylott.Medium
open Aylott

def stringPatterns : StringKind → Array Pattern
  | .psiMinus => #[⟨Complex.real invSqrt2, #[Phasor.horizontal, Phasor.vertical]⟩,
                   ⟨Complex.real (-invSqrt2), #[Phasor.vertical, Phasor.horizontal]⟩]
  | .psiPlus => #[⟨Complex.real invSqrt2, #[Phasor.horizontal, Phasor.vertical]⟩,
                  ⟨Complex.real invSqrt2, #[Phasor.vertical, Phasor.horizontal]⟩]

/-- An analyser at director theta. -/
def analyser (theta : Float) : Ports := ⟨Phasor.director theta, Phasor.director (theta + halfPi)⟩

/-- A deterministic pseudo-random angle. -/
def angle (i : Nat) : Float := Float.sin (i.toFloat * 7.3) * pi

/-- Every order of clamping n ends. -/
def orders : List Nat → List (List Nat)
  | [] => [[]]
  | x :: rest => (orders rest).flatMap (insertEverywhere x)
where
  insertEverywhere (x : Nat) : List Nat → List (List Nat)
    | [] => [[x]]
    | y :: ys => (x :: y :: ys) :: (insertEverywhere x ys).map (y :: ·)

def spread (pats : Array Pattern) (ports : Array Ports) : Float :=
  let n := ports.size
  let mean := chain pats ports
  (orders (List.range n)).foldl (fun m o =>
    let j := chainOrder ports o pats 1 0 (Array.replicate (2 ^ n) 0)
    (List.range (2 ^ n)).foldl (fun m i => max m (Float.abs (j[i]! - mean[i]!))) m) 0

def singleFirst (j : Joint) : Float :=
  (List.range j.size).foldl (fun acc i => if i % 2 == 0 then acc + j[i]! else acc) 0

/-- x in scientific notation. -/
def sci (x : Float) : String :=
  if x == 0 then "0" else
  let e := Float.floor (Float.log10 (Float.abs x))
  s!"{x / Float.pow 10 e}e{e.toInt64}"

def total (j : Joint) : Float := j.foldl (· + ·) 0

def main : IO Unit := do
  for kind in [StringKind.psiMinus, StringKind.psiPlus] do
    let mut eChain : Float := 0
    let mut eDeriv : Float := 0
    let mut sp : Float := 0
    let mut norm : Float := 0
    for i in [0:200] do
      let (ta, tb) := (angle (2 * i), angle (2 * i + 1))
      let ports := #[analyser ta, analyser tb]
      let j := chain (stringPatterns kind) ports
      let g := stringCircle kind (2 * ta) (2 * tb)
      eChain := max eChain (Float.abs (g.e - productMean j 2))
      let h := 1e-6
      let dA := ((stringCircle kind (2 * ta + h) (2 * tb)).e - (stringCircle kind (2 * ta - h) (2 * tb)).e) / (2 * h)
      let dB := ((stringCircle kind (2 * ta) (2 * tb + h)).e - (stringCircle kind (2 * ta) (2 * tb - h)).e) / (2 * h)
      eDeriv := max eDeriv (max (Float.abs (dA - g.dA)) (Float.abs (dB - g.dB)))
      sp := max sp (spread (stringPatterns kind) ports)
      norm := max norm (Float.abs (total j - 1))
    IO.println s!"(a,b,d) {repr kind}: |circle - chain| <= {sci eChain}  |dE - central diff| <= {sci eDeriv}  order spread {sci sp}  |sum - 1| <= {sci norm}"
    let singles := (List.range 5).map fun i => singleFirst (chain (stringPatterns kind) #[analyser (angle 1), analyser (angle (i + 3))])
    IO.println s!"(c) {repr kind}: P(end 1 = +) as the far setting moves: {singles}"
  let stretch := stretched 0.961 0.276
  let polar (t : Float) : Ports := ⟨Phasor.director (halfPi - t), Phasor.director (-t)⟩
  let sSingles := (List.range 5).map fun i => singleFirst (chain stretch #[polar (angle 1), polar (angle (i + 3))])
  IO.println s!"(b) stretch: order spread {sci (spread stretch #[polar (angle 1), polar (angle 2)])}"
  IO.println s!"(c) stretch: P(end 1 = +) as the far setting moves: {sSingles}"
  let ghz := junction #[true, false, false, true]
  let eq (mu : Float) : Ports :=
    ⟨⟨Complex.real invSqrt2, ⟨invSqrt2 * Float.cos mu, invSqrt2 * Float.sin mu⟩⟩,
     ⟨Complex.real invSqrt2, ⟨-invSqrt2 * Float.cos mu, -invSqrt2 * Float.sin mu⟩⟩⟩
  let settings (i : Nat) := #[eq (angle 1), eq (angle (i + 2)), eq (angle (i + 3)), eq (angle (i + 4))]
  IO.println s!"(b,d) junction: order spread {sci (spread ghz (settings 0))}  sum {total (chain ghz (settings 0))}"
  IO.println s!"(c) junction: P(leg 1 = +) as the other legs move: {(List.range 4).map fun i => singleFirst (chain ghz (settings i))}"
  let products := ["xxxx", "xyxy", "xxyy", "xyyx"].map fun b =>
    let ports := b.toList.toArray.map fun c => if c == 'x' then eq 0 else eq halfPi
    productMean (chain ghz ports) 4
  IO.println s!"junction products xxxx xyxy xxyy xyyx: {products}"
