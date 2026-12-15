import Theories.Standard.Defs

/-!
# standard: what has to be proved (the part a human reviews; the proofs are in `Solution.lean`)
-/

namespace Theories.Standard

open PhysicsEvals

/-- The rational functions the cross-check samples are the line element. -/
theorem computed : metric.ComputedBy metricQ := sorry

/-- `γ = 1`, `β = 1` follow from the line element. -/
theorem ppn : metric.SatisfiesPPN claim := sorry

/-- Perihelion advance: exactly the general-relativistic value. -/
theorem perihelion : perihelionFactor metric.gamma metric.beta = 1 := sorry

/-- Light deflection: exactly the general-relativistic value. -/
theorem deflection : deflectionFactor metric.gamma = 1 := sorry

/-! ## The same solution in other radial coordinates -/

theorem areal_ppn : schwarzschildAreal.SatisfiesPPN claim := sorry

theorem harmonic_ppn : schwarzschildHarmonic.SatisfiesPPN claim := sorry

/-- The isotropic form is the areal form after `r = ρ (1 + U/2)²`, away from the
two points where either expression divides by zero. -/
theorem isotropic_is_reparam_of_areal (u : ℝ) (h1 : u ≠ 2) (h2 : u ≠ -2) :
    (schwarzschildAreal.reparam fun u => (1 + u / 2) ^ 2).A u = metric.A u ∧
    (schwarzschildAreal.reparam fun u => (1 + u / 2) ^ 2).B u = metric.B u ∧
    (schwarzschildAreal.reparam fun u => (1 + u / 2) ^ 2).C u = metric.C u := sorry

end Theories.Standard
