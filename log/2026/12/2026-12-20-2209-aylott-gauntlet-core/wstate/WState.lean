/-
A2, frozen v0.2. Run with lake env lean --run from theories/aylott.
The comparison is an independent projection of |VHH> + |HVH> + |HHV>.
Only the reference squares an amplitude. The candidate is Aylott.chainOrder / chain.
-/
import Aylott.Medium
open Aylott

def zPort : Ports := ⟨.horizontal, .vertical⟩
def xPort : Ports :=
  ⟨⟨.real invSqrt2, .real invSqrt2⟩, ⟨.real invSqrt2, .real (-invSqrt2)⟩⟩

def wPatterns : Array Pattern :=
  let w := Complex.real (1 / Float.sqrt 3)
  #[⟨w, #[.vertical, .horizontal, .horizontal]⟩,
    ⟨w, #[.horizontal, .vertical, .horizontal]⟩,
    ⟨w, #[.horizontal, .horizontal, .vertical]⟩]

def minusAt (i k : Nat) : Bool := i / 2 ^ k % 2 == 1

-- Z labels H,V. X labels (H+V),(H−V) normalized. Bit 0 is lab A.
def coefficient (basis : String) (i k : Nat) (vertical : Bool) : Float :=
  if basis.toList[k]! == 'Z' then
    if minusAt i k == vertical then 1 else 0
  else if vertical && minusAt i k then -invSqrt2 else invSqrt2

def projection (basis : String) (i : Nat) (isW : Bool) : Float :=
  let term := fun (v : Nat → Bool) =>
    (List.range 3).foldl (fun p k => p * coefficient basis i k (v k)) (1 : Float)
  let amp := if isW then
      (term (· == 0) + term (· == 1) + term (· == 2)) / Float.sqrt 3
    else (term (fun _ => false) + term (fun _ => true)) * invSqrt2
  amp * amp

def ensure (p : Bool) (msg : String) : IO Unit := do
  unless p do throw <| IO.userError msg

def closeTo (x y : Float) : Bool := Float.abs (x - y) < 1e-12

def main : IO Unit := do
  for isW in [false, true] do
    let name := if isW then "W" else "GHZ"
    let pats := if isW then wPatterns else junction #[true,true,true]
    let mut bad := 0
    let mut worst := 0.0
    for basis in ["ZZZ","XZZ","ZXZ","ZZX","XXZ","XZX","ZXX","XXX"] do
      let ports := basis.toList.toArray.map fun b => if b == 'Z' then zPort else xPort
      let target := (Array.range 8).map fun i => projection basis i isW
      let byOrder := (orders [0,1,2]).map fun o =>
        chainOrder ports o pats 1 0 (Array.replicate 8 0)
      let mixed := chain pats ports
      for table in target :: mixed :: byOrder do
        ensure (table.all fun p => p >= 0 && p <= 1) s!"{name} {basis} invalid cell"
        ensure (closeTo (table.foldl (· + ·) 0) 1) s!"{name} {basis} invalid mass"
      let mut span := 0.0
      for i in [0:8] do
        let cells := byOrder.map fun law => law[i]!
        let lo := cells.foldl min 1
        let hi := cells.foldl max 0
        span := max span (hi - lo)
        let err := Float.abs (mixed[i]! - target[i]!)
        if err > 1e-9 then bad := bad + 1
        worst := max worst err
        if isW then
          IO.println s!"{name} {basis} cell {i}   min {lo}   max {hi}   mean {mixed[i]!}   reference {target[i]!}"
      unless isW do ensure (span < 1e-12) "GHZ order control failed"
      let cPlus := (mixed.extract 0 4).foldl (· + ·) 0
      IO.println s!"{name} {basis} max order range {span}   P(C+) {cPlus}"
      if isW && basis == "XXX" then
        ensure (closeTo mixed[0]! (9/40) && closeTo target[0]! (3/8)) "XXX witness changed"
      if isW && basis == "XXZ" then
        ensure (closeTo cPlus (26/45)) "XXZ witness changed"
      if isW && basis == "XZZ" then
        ensure (closeTo cPlus (2/3)) "XZZ control changed"
    IO.println s!"{name} mixed cells off by > 1e-9: {bad}/64, max error {worst}"
    ensure (if isW then bad > 0 else worst < 1e-12) "unexpected result"
