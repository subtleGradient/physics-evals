/- Test driver only. Binary64 carried by decimal UInt64 bits in both directions,
   avoiding Float rendering loss and preserving even non-finite outputs. -/
import Aylott.Medium
open Aylott

private partial def permutations (ks : List Nat) : List (List Nat) :=
  if ks.isEmpty then [[]] else
  ks.flatMap fun k => (permutations (ks.erase k)).map (k :: ·)

private def emit (name : String) (cells : Array Float) : IO Unit :=
  IO.println (name ++ " " ++ String.intercalate " " (cells.toList.map (toString ·.toBits)))

def main : IO Unit := do
  let input ← IO.getStdin
  repeat
    let line ← input.getLine
    if line.isEmpty then break
    let data := ((line.trimAscii.toString.splitOn " ").map String.toNat!).toArray
    let n := data[0]!
    let r := data[1]!
    let read (i : Nat) := Float.ofBits data[2+i]!.toUInt64
    let z (i : Nat) : Complex := ⟨read i, read (i+1)⟩
    let leg (i : Nat) : Phasor := ⟨z i, z (i+2)⟩
    let ports : Array Ports := (Array.range n).map fun k => ⟨leg (8*k), leg (8*k+4)⟩
    let pats : Array Pattern := (Array.range r).map fun j =>
      let i := 8*n + (4*n+2)*j
      ⟨z i, (Array.range n).map fun k => leg (i+2+4*k)⟩
    for order in permutations (List.range n) do
      emit (String.join (order.map toString))
        (chainOrder ports order pats 1 0 (Array.replicate (2^n) 0))
    emit "chain" (chain pats ports)
    emit "broken" (endsAlone pats ports)
