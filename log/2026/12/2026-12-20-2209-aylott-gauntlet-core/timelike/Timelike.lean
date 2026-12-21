/-
Gauntlet A1. A is recorded first in the lab. B's later setting varies.
The two logical clamping orders of the frozen chain remain equally weighted.
Run from theories/aylott with lake env lean --run <path>.
-/
import Aylott.Medium
open Aylott

def pair (w : Float) : Array Pattern :=
  #[⟨.real invSqrt2, #[.horizontal,.vertical]⟩,
    ⟨.real (w * invSqrt2), #[.vertical,.horizontal]⟩]

def polar (x : Float) : Ports := ⟨.director x, .director (x + halfPi)⟩

def circular : Ports :=
  ⟨⟨.real invSqrt2, ⟨0,invSqrt2⟩⟩, ⟨.real invSqrt2, ⟨0,-invSqrt2⟩⟩⟩

def settings : Array Ports :=
  ((Array.range 36).map fun k => polar (pi * k.toFloat / 36)).push circular

def sci (x : Float) : String :=
  if x == 0 then "0" else
  let e := Float.floor (Float.log10 (Float.abs x))
  s!"{x / Float.pow 10 e}e{e.toInt64}"

def main : IO Unit := do
  for (name, pats) in [("psi-", pair (-1)), ("psi+", pair 1),
                       ("stretch", stretched 0.961 0.276), ("product", stretched 1 0)] do
    let mut drift := 0.0
    let mut gap := 0.0
    let mut dependence := 0.0
    let mut norm := 0.0
    for a in settings do
      let mut lo := 1.0
      let mut hi := 0.0
      let mut jointMin := 1.0
      let mut jointMax := 0.0
      for b in settings do
        let ports := #[a,b]
        let law := fun o => chainOrder ports o pats 1 0 (Array.replicate 4 0)
        let ab := law [0,1]
        let ba := law [1,0]
        let mix := chain pats ports
        for table in [ab,ba,mix] do
          unless table.all (fun p => 0 <= p && p <= 1) do
            throw <| IO.userError s!"{name} invalid probability"
          norm := max norm (Float.abs (table.foldl (· + ·) 0 - 1))
        for k in [0:4] do
          gap := max gap (Float.abs (ab[k]! - ba[k]!))
        let recorded := mix[0]! + mix[2]!
        lo := min lo recorded
        hi := max hi recorded
        jointMin := min jointMin mix[0]!
        jointMax := max jointMax mix[0]!
      drift := max drift (hi - lo)
      dependence := max dependence (jointMax - jointMin)
    IO.println s!"{name}: cell gap {sci gap}, A+ range {sci drift}, ++ range {sci dependence}, normalization error {sci norm}"
    -- Sensitivity control. We must actually move correlations or joint cells.
    unless dependence > 0.25 && gap < 1e-12 && drift < 1e-12 && norm < 1e-12 do
      throw <| IO.userError s!"{name} failed"
