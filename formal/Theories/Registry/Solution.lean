import Theories.Registry.Defs
import Theories.Standard.Solution
import Theories.BinyaminAT.Solution
import Theories.Nordstrom.Solution
import Theories.ClaudeMedium.Solution

/-!
# registry: proofs (untrusted; checked against `Challenge.lean` by comparator)
-/

namespace Theories

open PhysicsEvals

theorem registry_sound :
    List.Forall₂ (fun (e : Entry) (m : StaticMetric) => m.ComputedBy e.metricQ ∧ m.SatisfiesPPN e.claim)
      registry lineElements :=
  .cons ⟨Standard.computed, Standard.ppn⟩ <|
  .cons ⟨BinyaminAT.isotropic_computed, BinyaminAT.isotropic_ppn⟩ <|
  .cons ⟨BinyaminAT.areal_computed, BinyaminAT.areal_ppn⟩ <|
  .cons ⟨Nordstrom.computed, Nordstrom.ppn⟩ <|
  .cons ⟨ClaudeMedium.computed, ClaudeMedium.ppn⟩ .nil

end Theories
