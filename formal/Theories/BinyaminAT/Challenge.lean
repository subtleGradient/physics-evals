import Theories.BinyaminAT.Defs

/-!
# binyamin-at: what has to be proved (the part a human reviews; the proofs are in `Solution.lean`)
-/

namespace Theories.BinyaminAT

open PhysicsEvals

/-! ## variant isotropic -/

theorem isotropic_computed : isotropicMetric.ComputedBy isotropicMetricQ := sorry

/-- `γ = 1` but `β = 0`: the isotropic form has no `U²` term in `g₀₀`. -/
theorem isotropic_ppn : isotropicMetric.SatisfiesPPN isotropicClaim := sorry

/-- Perihelion advance: 4/3 of the general-relativistic value. -/
theorem isotropic_perihelion :
    perihelionFactor isotropicMetric.gamma isotropicMetric.beta = 4 / 3 := sorry

/-- Light deflection: the general-relativistic value. -/
theorem isotropic_deflection : deflectionFactor isotropicMetric.gamma = 1 := sorry

/-! ## variant areal -/

theorem areal_computed : arealMetric.ComputedBy arealMetricQ := sorry

/-- The areal form is the Schwarzschild line element in the areal radius. -/
theorem areal_eq_schwarzschild : arealMetric = Theories.Standard.schwarzschildAreal := sorry

theorem areal_ppn : arealMetric.SatisfiesPPN arealClaim := sorry

theorem areal_perihelion : perihelionFactor arealMetric.gamma arealMetric.beta = 1 := sorry

/-! ## the two variants are different physics -/

/-- No regular change of radial coordinate turns the isotropic form into the
areal one. -/
theorem variants_inequivalent (f : ℝ → ℝ) (hf : StaticMetric.RadialChange f) :
    isotropicMetric.reparam f ≠ arealMetric := sorry

end Theories.BinyaminAT
