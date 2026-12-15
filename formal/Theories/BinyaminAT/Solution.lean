import Theories.BinyaminAT.Defs
import PhysicsEvals.Calculus

/-!
# binyamin-at: proofs (untrusted; checked against `Challenge.lean` by comparator)
-/

namespace Theories.BinyaminAT

open PhysicsEvals Filter Topology

theorem isotropic_computed : isotropicMetric.ComputedBy isotropicMetricQ := by
  intro w
  simp [isotropicMetric, isotropicMetricQ]

theorem isotropic_ppn : isotropicMetric.SatisfiesPPN isotropicClaim := by
  refine StaticMetric.satisfiesPPN_of_hasDerivAt (A' := fun _ => -2) (a₂ := 0) (b₁ := 2) (c₁ := 2)
    (by simp [isotropicMetric]) (by simp [isotropicMetric]) (by simp [isotropicMetric])
    ?_ rfl ?_ ?_ ?_ ?_ ?_
  · exact Eventually.of_forall fun w => hasDerivAt_one_sub_two_mul w
  · exact hasDerivAt_const _ _
  · exact hasDerivAt_inv_one_sub_two_mul_zero
  · exact hasDerivAt_inv_one_sub_two_mul_zero
  · simp [isotropicClaim]
  · simp [isotropicClaim]

theorem isotropic_perihelion :
    perihelionFactor isotropicMetric.gamma isotropicMetric.beta = 4 / 3 := by
  rw [isotropic_ppn.gamma_eq, isotropic_ppn.beta_eq]; norm_num [perihelionFactor, isotropicClaim]

theorem isotropic_deflection : deflectionFactor isotropicMetric.gamma = 1 := by
  rw [isotropic_ppn.gamma_eq]; norm_num [deflectionFactor, isotropicClaim]

theorem areal_computed : arealMetric.ComputedBy arealMetricQ := by
  intro w
  simp [arealMetric, arealMetricQ]

theorem areal_eq_schwarzschild : arealMetric = Theories.Standard.schwarzschildAreal := rfl

theorem areal_ppn : arealMetric.SatisfiesPPN arealClaim := by
  refine StaticMetric.satisfiesPPN_of_hasDerivAt (A' := fun _ => -2) (a₂ := 0) (b₁ := 2) (c₁ := 0)
    (by simp [arealMetric]) (by simp [arealMetric]) (by simp [arealMetric]) ?_ rfl ?_ ?_ ?_ ?_ ?_
  · exact Eventually.of_forall fun w => hasDerivAt_one_sub_two_mul w
  · exact hasDerivAt_const _ _
  · exact hasDerivAt_inv_one_sub_two_mul_zero
  · exact hasDerivAt_const _ _
  · simp [arealClaim]
  · simp [arealClaim]

theorem areal_perihelion : perihelionFactor arealMetric.gamma arealMetric.beta = 1 := by
  rw [areal_ppn.gamma_eq, areal_ppn.beta_eq]; norm_num [perihelionFactor, arealClaim]

theorem variants_inequivalent (f : ℝ → ℝ) (hf : StaticMetric.RadialChange f) :
    isotropicMetric.reparam f ≠ arealMetric := by
  intro h
  have h1 := StaticMetric.beta_reparam isotropic_ppn.regular isotropic_ppn.normalised hf
  rw [h, areal_ppn.beta_eq, isotropic_ppn.beta_eq] at h1
  norm_num [arealClaim, isotropicClaim] at h1

end Theories.BinyaminAT
