import Theories.Registry.Defs

/-!
# registry: what has to be proved (the part a human reviews; the proofs are in `Solution.lean`)
-/

namespace Theories

open PhysicsEvals

/-- Entry by entry: the printed rational functions compute the named line
element, which is regular and Newtonian-normalised and has the printed
Eddington–Robertson parameters. -/
theorem registry_sound :
    List.Forall₂ (fun (e : Entry) (m : StaticMetric) => m.ComputedBy e.metricQ ∧ m.SatisfiesPPN e.claim)
      registry lineElements := sorry

end Theories
