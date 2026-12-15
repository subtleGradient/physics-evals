import Theories.ClaudeMedium.Defs

/-!
# claude-medium: what has to be proved (the part a human reviews; the proofs are in `Solution.lean`)
-/

namespace Theories.ClaudeMedium

open PhysicsEvals Filter Topology

/-! ## river: the flow line element is the static one -/

/-- With `dT = dt − v dr/(c² − v²)` the river form is diagonal, with
`A = 1 − v²/c²` and `B = 1/(1 − v²/c²)`. -/
theorem river_diagonal (c v dt dr : ℝ) (hv : v ^ 2 < c ^ 2) :
    riverForm c v dt dr
      = diagonalForm c (1 - v ^ 2 / c ^ 2) (1 / (1 - v ^ 2 / c ^ 2)) (staticTime c v dt dr) dr :=
  sorry

/-- For the inflow `v² = 2μ/r` those coefficients are `metric` at `w = μ/(r c²)`. -/
theorem river_metric (μ r c v : ℝ) (hr : r ≠ 0) (hc : c ≠ 0) (hv : v ^ 2 = 2 * μ / r) :
    metric.A (μ / (r * c ^ 2)) = 1 - v ^ 2 / c ^ 2 ∧
    metric.B (μ / (r * c ^ 2)) = 1 / (1 - v ^ 2 / c ^ 2) := sorry

theorem computed : metric.ComputedBy metricQ := sorry

/-- `γ = β = 1` follow from the line element. -/
theorem ppn : metric.SatisfiesPPN claim := sorry

theorem perihelion : perihelionFactor metric.gamma metric.beta = 1 := sorry

/-! ## capillary-simple -/

/-- The closed form solves the constitutive equation `μ(g/a₀) g = g_bar`. -/
theorem simple_solves (a₀ gbar : ℝ) (ha : 0 < a₀) (hg : 0 < gbar) :
    simpleMu (simpleG a₀ gbar / a₀) * simpleG a₀ gbar = gbar := sorry

/-- The closed form is the response `ν` applied to `g_bar`. -/
theorem simple_eq_response (a₀ gbar : ℝ) (ha : 0 < a₀) (hg : 0 < gbar) :
    simpleG a₀ gbar = observedAcceleration simpleNu a₀ gbar := sorry

/-- Newtonian and deep limits both hold. -/
theorem simple_response : IsWeakFieldResponse simpleNu := sorry

/-- At high acceleration the extra pull does not die: `g − g_bar → a₀`.
(This is what fails the Mercury eval.) -/
theorem simple_excess (a₀ : ℝ) (ha : 0 < a₀) :
    Tendsto (fun gbar => simpleG a₀ gbar - gbar) atTop (𝓝 a₀) := sorry

/-! ## capillary (screened) -/

theorem screened_eq_response (a₀ gbar : ℝ) :
    screenedG a₀ gbar = observedAcceleration screenedNu a₀ gbar := sorry

/-- Newtonian and deep limits both hold. -/
theorem screened_response : IsWeakFieldResponse screenedNu := sorry

/-- The extra pull in closed form (`medium.capillary_excess`). -/
theorem screened_excess_eq (a₀ gbar : ℝ) (ha : 0 < a₀) (hg : 0 < gbar) :
    screenedG a₀ gbar - gbar
      = gbar * Real.exp (-Real.sqrt (gbar / a₀)) / (1 - Real.exp (-Real.sqrt (gbar / a₀))) :=
  sorry

/-- At high acceleration the extra pull dies: `g − g_bar → 0`. -/
theorem screened_excess (a₀ : ℝ) (ha : 0 < a₀) :
    Tendsto (fun gbar => screenedG a₀ gbar - gbar) atTop (𝓝 0) := sorry

end Theories.ClaudeMedium
