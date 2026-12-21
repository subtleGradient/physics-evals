/- Synthetic timing fixture, compiled separately against each frozen Medium.lean.
   No calibration, protocol overhead, order harness or official inputs. -/
import Aylott.Medium
open Aylott

def equatorial (angle : Float) : Ports :=
  let h := Complex.real invSqrt2
  let x := invSqrt2 * Float.cos angle
  let y := invSqrt2 * Float.sin angle
  ⟨⟨h, ⟨x,y⟩⟩, ⟨h, ⟨-x,-y⟩⟩⟩

/-- A full probability table must be materialized before the clock can stop. -/
@[noinline] def finish (cells : Joint) : IO (Nat × Joint) := do
  let t ← IO.monoNanosNow
  return (t, cells)

/-- Oracle only. For an equal all-H/all-V superposition on equatorial ports
each minus sign reverses the interference term. -/
def check (n : Nat) (phase : Float) (cells : Joint) : IO Float := do
  let size := 2^n
  unless cells.size == size do throw (IO.userError "wrong table size")
  let c := Float.cos phase
  let mut err := 0.0
  let mut total := 0.0
  for i in [:size] do
    let x := cells[i]!
    unless x.isFinite && x > 0 && x < 1 do throw (IO.userError "non-interior cell")
    let mut sign := 1.0
    for k in [:n] do
      if i.testBit k then sign := -sign
    let expected := (1 + sign*c) / size.toFloat
    err := max err (Float.abs (x - expected))
    total := total + x
  let worst := max err (Float.abs (total - 1))
  if worst > 1e-9 then throw (IO.userError "cell or total error above 1e-9")
  return worst

def main (args : List String) : IO Unit := do
  let n := args[0]!.toNat!
  let count := args[1]!.toNat!
  let block := args[2]!.toNat!
  let pats := junction (Array.replicate n true)
  let mut elapsed := 0
  let mut worst := 0.0
  for i in [0:count+1] do
    -- Different settings each time, with total phase in [0.8,1.6].
    let angles := (Array.range n).map fun k =>
      (1.2 + 0.4 * Float.sin (i + 17*k + 101*block).toFloat) / n.toFloat
    let ports := angles.map equatorial
    let start ← IO.monoNanosNow
    let (stop, cells) ← finish (chain pats ports)
    let err ← check n (angles.foldl (· + ·) 0) cells
    worst := max worst err
    if i > 0 then elapsed := elapsed + (stop - start)
  IO.println s!"{elapsed} {worst.toBits}"
