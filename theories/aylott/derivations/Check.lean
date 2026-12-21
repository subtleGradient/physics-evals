/-
Numerical checks of the laws that Float cannot prove (not run by the theory, not charged):
  (a) the circle form of a string equals the generic phasor chain (Psi-, Psi+), and its derivatives equal
      central differences;
  (b) every clamping order gives one joint law (spread between orders), for strings, the stretch, the junction;
  (c) no signalling: each end's singles do not move with the other ends' settings (1/2 for Psi+-, the junction;
      the stretch's own value for NIST);
  (d) the measure is normalized: every joint law sums to 1.
  (e) the old W and cancellation counterexamples, including exactly dark branches.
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
  let chosen := chain pats ports
  (orders (List.range n)).foldl (fun m o =>
    let j := chainOrder ports o pats 1 0 (Array.replicate (2 ^ n) 0)
    (List.range (2 ^ n)).foldl (fun m i => max m (Float.abs (j[i]! - chosen[i]!))) m) 0

def singleFirst (j : Joint) : Float :=
  (List.range j.size).foldl (fun acc i => if i % 2 == 0 then acc + j[i]! else acc) 0

/-- x in scientific notation. -/
def sci (x : Float) : String :=
  if x == 0 then "0" else
  let e := Float.floor (Float.log10 (Float.abs x))
  s!"{x / Float.pow 10 e}e{e.toInt64}"

def total (j : Joint) : Float := j.foldl (· + ·) 0

def close (x y : Float) : Bool := x.isFinite && Float.abs (x-y) < 1e-12

/-- Check the W witness in every order. Also check an aligned port for
which one minus arc used to leave an exactly dark child with nonzero mass. -/
def regressions : IO Unit := do
  let h := Phasor.horizontal
  let v := Phasor.vertical
  let z : Ports := ⟨h, v⟩
  let x : Ports := ⟨⟨.real invSqrt2, .real invSqrt2⟩, ⟨.real invSqrt2, .real (-invSqrt2)⟩⟩
  let w : Array Pattern := #[⟨.real 1, #[v,h,h]⟩, ⟨.real 1, #[h,v,h]⟩, ⟨.real 1, #[h,h,v]⟩]
  for o in orders [0,1,2] do
    let cases : List (Array Ports × Float × Float) :=
      [(#[x,x,x], 3/8, 1/2), (#[x,z,z], 1/6, 2/3), (#[x,x,z], 1/3, 2/3)]
    for (ports, ppp, pc) in cases do
      let j := chainOrder ports o w 1 0 (Array.replicate 8 0)
      unless j.all (fun p => p.isFinite && p >= 0) && close (total j) 1 &&
          close j[0]! ppp && close (total (j.extract 0 4)) pc do
        throw (IO.userError s!"W failure in order {o}: {j}")
  let big := (2 : Float)^28
  let pair : Array Pattern := #[⟨.real (big+1), #[h,h]⟩, ⟨.real (-big), #[h,h]⟩, ⟨.real 1, #[v,v]⟩]
  let a := 1 / Float.sqrt 65
  let aligned : Ports := ⟨⟨.real a, .real (8*a)⟩, ⟨.real (-8*a), .real a⟩⟩
  let dark := chain #[⟨.real 1, #[⟨.real 1, .real 8⟩,h]⟩] #[aligned,z]
  unless close (chain pair #[z,z])[0]! 0.5 && close (total dark) 1 && close dark[0]! 1 do
    throw (IO.userError "cancellation or dark child")
  IO.println "(e) W in all six orders, cancellation and dark-child checks passed"

def main : IO Unit := do
  regressions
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
    unless eChain < 1e-12 && eDeriv < 2e-9 && sp < 1e-12 && norm < 1e-12 do
      throw (IO.userError s!"string regression {repr kind}")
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
  unless (products.zip ([1, 1, 1, -1] : List Float)).all (fun (x,y) => close x y) do
    throw (IO.userError "junction products")
