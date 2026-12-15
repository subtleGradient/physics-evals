import Theories.Nordstrom.Defs

/-!
# nordstrom: what has to be proved (the part a human reviews; the proofs are in `Solution.lean`)
-/

namespace Theories.Nordstrom

open PhysicsEvals

theorem computed : metric.ComputedBy metricQ := sorry

/-- `γ = −1`, `β = 1/2` follow from the line element. -/
theorem ppn : metric.SatisfiesPPN claim := sorry

/-- Perihelion: a regression, −1/6 of the general-relativistic advance. -/
theorem perihelion : perihelionFactor metric.gamma metric.beta = -1 / 6 := sorry

/-- Light is not deflected (the metric is conformally flat). -/
theorem deflection : deflectionFactor metric.gamma = 0 := sorry

end Theories.Nordstrom
