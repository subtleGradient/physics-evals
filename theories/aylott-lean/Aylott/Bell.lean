/-
Observable handlers for the quantum pack.  Each returns the outputs for one question or the
reason to abstain.  Phase 1: every observable abstains.
-/
import Lean.Data.Json
import Aylott.Medium
import Aylott.Apparatus
open Lean

namespace Aylott.Bell

/-- What a handler gives back: outputs, optional sigma, and the number of numbers it fitted. -/
structure Reply where
  outputs : Json
  sigma : Option Json := none
  fitted : Nat := 0

def pending : String :=
  "the C4 medium is not yet written in Lean (see theories/aylott-lean/README.md)"

def answer (observable : String) (_inputs : Json) (_request : Json) : Except String Reply :=
  match observable with
  | "bell.correlations" => throw s!"{observable}: {pending}"
  | "bell.ch_ratio" => throw s!"{observable}: {pending}"
  | "bell.correlation_scan" => throw s!"{observable}: {pending}"
  | "ghz.fourth_correlation" => throw s!"{observable}: {pending}"
  | _ => throw s!"{observable}: not claimed by this row"

end Aylott.Bell
