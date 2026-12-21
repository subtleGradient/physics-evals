/- Numerical checks only. Run via check.py in this directory from the repository root. -/
import Aylott.Medium
open Aylott

def h := Phasor.horizontal
def v := Phasor.vertical
def z : Ports := ⟨h, v⟩
def x : Ports :=
  ⟨⟨Complex.real invSqrt2, Complex.real invSqrt2⟩,
   ⟨Complex.real invSqrt2, Complex.real (-invSqrt2)⟩⟩
def tilt : Ports :=
  ⟨⟨Complex.real 0.6, Complex.real 0.8⟩, ⟨Complex.real 0.8, Complex.real (-0.6)⟩⟩

-- Common scale cancels in both shares and directions.
def pat (w : Float) (a b c : Phasor) : Pattern := ⟨Complex.real w, #[a,b,c]⟩
def spectator := #[pat 2 h h h, pat 1 v v h]
def triple := spectator.push (pat 1 h v v)
def parity := triple.push (pat 1 v h v)
def expanded := parity.set! 0 (pat 1 h h h)
def compact := #[pat 1 x.along x.along x.along, pat 1 x.across x.across x.across]

def report (name : String) (pats : Array Pattern) (ports : Array Ports) : IO Unit := do
  let emit (label : String) (j : Joint) :=
    IO.println (String.intercalate " " ([name, label] ++ j.toList.map (fun p => toString (p * 1e8))))
  for order in orders (List.range ports.size) do
    emit (String.join (order.map toString))
      (chainOrder ports order pats 1 0 (Array.replicate (2 ^ ports.size) 0))
  emit "mix" (chain pats ports)

def main : IO Unit := do
  report "stretch" (stretched 2 1) #[x,x]
  report "ghz" (junction #[true,true,true]) #[x,x,z]
  report "compact" compact #[x,tilt,z]
  report "expanded" expanded #[x,tilt,z]
  report "spectator" spectator #[x,x,z]
  for (name,pats) in [("triple",triple),("parity",parity)] do
    report (name ++ "_ZXZ") pats #[z,x,z]
    report (name ++ "_XXZ") pats #[x,x,z]
