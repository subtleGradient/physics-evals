import Theories.ClaudeMedium.Defs
import PhysicsEvals.Calculus

/-!
# claude-medium: proofs (untrusted; checked against `Challenge.lean` by comparator)
-/

namespace Theories.ClaudeMedium

open PhysicsEvals Filter Topology

/-! ## river -/

theorem river_diagonal (c v dt dr : ℝ) (hv : v ^ 2 < c ^ 2) :
    riverForm c v dt dr
      = diagonalForm c (1 - v ^ 2 / c ^ 2) (1 / (1 - v ^ 2 / c ^ 2)) (staticTime c v dt dr) dr := by
  have hc : c ^ 2 ≠ 0 := (lt_of_le_of_lt (sq_nonneg v) hv).ne'
  have hd : c ^ 2 - v ^ 2 ≠ 0 := (sub_pos.mpr hv).ne'
  have hc' : c ≠ 0 := by rintro rfl; norm_num at hc
  have h1 : 1 - v ^ 2 / c ^ 2 = (c ^ 2 - v ^ 2) / c ^ 2 := by field_simp
  unfold riverForm diagonalForm staticTime
  rw [h1]
  field_simp
  ring

theorem river_metric (μ r c v : ℝ) (hr : r ≠ 0) (hc : c ≠ 0) (hv : v ^ 2 = 2 * μ / r) :
    metric.A (μ / (r * c ^ 2)) = 1 - v ^ 2 / c ^ 2 ∧
    metric.B (μ / (r * c ^ 2)) = 1 / (1 - v ^ 2 / c ^ 2) := by
  have h : 2 * (μ / (r * c ^ 2)) = v ^ 2 / c ^ 2 := by
    rw [hv]; field_simp
  simp only [metric]
  rw [h]
  exact ⟨rfl, rfl⟩

theorem computed : metric.ComputedBy metricQ := by
  intro w
  simp [metric, metricQ]

theorem ppn : metric.SatisfiesPPN claim := by
  refine StaticMetric.satisfiesPPN_of_hasDerivAt (A' := fun _ => -2) (a₂ := 0) (b₁ := 2) (c₁ := 0)
    (by simp [metric]) (by simp [metric]) (by simp [metric]) ?_ rfl ?_ ?_ ?_ ?_ ?_
  · exact Eventually.of_forall fun w => hasDerivAt_one_sub_two_mul w
  · exact hasDerivAt_const _ _
  · exact hasDerivAt_inv_one_sub_two_mul_zero
  · exact hasDerivAt_const _ _
  · simp [claim]
  · simp [claim]

theorem perihelion : perihelionFactor metric.gamma metric.beta = 1 := by
  rw [ppn.gamma_eq, ppn.beta_eq]; norm_num [perihelionFactor, claim]

/-! ## capillary-simple -/

/-- `√(g² + 4 g a₀) = g √(1 + 4 a₀/g)` for `g > 0`. -/
private theorem sqrt_factor (a₀ g : ℝ) (hg : 0 < g) :
    Real.sqrt (g ^ 2 + 4 * g * a₀) = g * Real.sqrt (1 + 4 * a₀ / g) := by
  have h : g ^ 2 + 4 * g * a₀ = g ^ 2 * (1 + 4 * a₀ / g) := by field_simp
  rw [h, Real.sqrt_mul (sq_nonneg g), Real.sqrt_sq hg.le]

theorem simple_solves (a₀ gbar : ℝ) (ha : 0 < a₀) (hg : 0 < gbar) :
    simpleMu (simpleG a₀ gbar / a₀) * simpleG a₀ gbar = gbar := by
  have hs0 : 0 ≤ Real.sqrt (gbar ^ 2 + 4 * gbar * a₀) := Real.sqrt_nonneg _
  have hs2 : Real.sqrt (gbar ^ 2 + 4 * gbar * a₀) ^ 2 = gbar ^ 2 + 4 * gbar * a₀ :=
    Real.sq_sqrt (by positivity)
  have hG : 0 < simpleG a₀ gbar := by unfold simpleG; positivity
  have hq : simpleG a₀ gbar ^ 2 = gbar * (a₀ + simpleG a₀ gbar) := by
    unfold simpleG; linear_combination (1 / 4) * hs2
  have hne : a₀ + simpleG a₀ gbar ≠ 0 := by positivity
  unfold simpleMu
  have : simpleG a₀ gbar / a₀ / (1 + simpleG a₀ gbar / a₀) * simpleG a₀ gbar
      = simpleG a₀ gbar ^ 2 / (a₀ + simpleG a₀ gbar) := by
    field_simp
  rw [this, hq]
  field_simp

theorem simple_eq_response (a₀ gbar : ℝ) (ha : 0 < a₀) (hg : 0 < gbar) :
    simpleG a₀ gbar = observedAcceleration simpleNu a₀ gbar := by
  unfold simpleG observedAcceleration simpleNu
  rw [sqrt_factor a₀ gbar hg]
  have h : 4 / (gbar / a₀) = 4 * a₀ / gbar := by field_simp
  rw [h]
  ring

theorem simple_response : IsWeakFieldResponse simpleNu := by
  constructor
  · -- ν → 1 at infinity
    have h1 : Tendsto (fun y : ℝ => 4 / y) atTop (𝓝 0) := tendsto_const_nhds.div_atTop tendsto_id
    have h2 : Tendsto (fun y : ℝ => Real.sqrt (1 + 4 / y)) atTop (𝓝 (Real.sqrt (1 + 0))) :=
      (Real.continuous_sqrt.tendsto _).comp (tendsto_const_nhds.add h1)
    have h3 : Tendsto (fun y : ℝ => (1 + Real.sqrt (1 + 4 / y)) / 2) atTop
        (𝓝 ((1 + Real.sqrt (1 + 0)) / 2)) := (tendsto_const_nhds.add h2).div_const 2
    have h4 : (1 + Real.sqrt (1 + 0)) / 2 = (1 : ℝ) := by simp
    rw [h4] at h3
    exact h3
  · -- ν(y) √y = (√y + √(y + 4))/2 → 1 as y → 0⁺
    have hc : Continuous fun y : ℝ => (Real.sqrt y + Real.sqrt (y + 4)) / 2 := by fun_prop
    have h0 : (Real.sqrt 0 + Real.sqrt (0 + 4)) / 2 = (1 : ℝ) := by
      have : Real.sqrt 4 = 2 := by
        rw [show (4 : ℝ) = 2 ^ 2 by norm_num]; exact Real.sqrt_sq (by norm_num)
      simp [this]
    have h1 : Tendsto (fun y : ℝ => (Real.sqrt y + Real.sqrt (y + 4)) / 2) (𝓝[>] 0) (𝓝 1) := by
      have := (hc.tendsto 0).mono_left (nhdsWithin_le_nhds (s := Set.Ioi 0))
      rwa [h0] at this
    refine h1.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with y hy
    have hy0 : (0 : ℝ) < y := hy
    have e : Real.sqrt (1 + 4 / y) * Real.sqrt y = Real.sqrt (y + 4) := by
      rw [← Real.sqrt_mul (by positivity)]
      congr 1
      field_simp
    unfold simpleNu
    linear_combination (-1 / 2) * e

theorem simple_excess (a₀ : ℝ) (ha : 0 < a₀) :
    Tendsto (fun gbar => simpleG a₀ gbar - gbar) atTop (𝓝 a₀) := by
  have h1 : Tendsto (fun g : ℝ => 4 * a₀ / g) atTop (𝓝 0) := tendsto_const_nhds.div_atTop tendsto_id
  have h2 : Tendsto (fun g : ℝ => Real.sqrt (1 + 4 * a₀ / g)) atTop (𝓝 (Real.sqrt (1 + 0))) :=
    (Real.continuous_sqrt.tendsto _).comp (tendsto_const_nhds.add h1)
  have h3 : Tendsto (fun g : ℝ => 2 * a₀ / (1 + Real.sqrt (1 + 4 * a₀ / g))) atTop
      (𝓝 (2 * a₀ / (1 + Real.sqrt (1 + 0)))) :=
    tendsto_const_nhds.div (tendsto_const_nhds.add h2) (by simp)
  have h4 : 2 * a₀ / (1 + Real.sqrt (1 + 0)) = a₀ := by simp; ring
  rw [h4] at h3
  refine h3.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with g hg
  have ht0 : 0 ≤ Real.sqrt (1 + 4 * a₀ / g) := Real.sqrt_nonneg _
  have ht2 : Real.sqrt (1 + 4 * a₀ / g) ^ 2 = 1 + 4 * a₀ / g := Real.sq_sqrt (by positivity)
  unfold simpleG
  rw [sqrt_factor a₀ g hg]
  have hne : 1 + Real.sqrt (1 + 4 * a₀ / g) ≠ 0 := by positivity
  rw [div_eq_iff hne]
  have ht2' : g * Real.sqrt (1 + 4 * a₀ / g) ^ 2 = g + 4 * a₀ := by
    rw [ht2]; field_simp
  linear_combination (-1 / 2) * ht2'

/-! ## capillary (screened) -/

theorem screened_eq_response (a₀ gbar : ℝ) :
    screenedG a₀ gbar = observedAcceleration screenedNu a₀ gbar := by
  unfold screenedG observedAcceleration screenedNu
  ring

theorem screened_response : IsWeakFieldResponse screenedNu := by
  constructor
  · have h1 : Tendsto (fun y : ℝ => Real.exp (-Real.sqrt y)) atTop (𝓝 0) :=
      Real.tendsto_exp_neg_atTop_nhds_zero.comp Real.tendsto_sqrt_atTop
    have h2 : Tendsto (fun y : ℝ => 1 / (1 - Real.exp (-Real.sqrt y))) atTop (𝓝 (1 / (1 - 0))) :=
      tendsto_const_nhds.div (tendsto_const_nhds.sub h1) (by norm_num)
    have h3 : (1 : ℝ) / (1 - 0) = 1 := by norm_num
    rw [h3] at h2
    exact h2
  · -- (1 − e^{−s})/s → 1 as s → 0, s ≠ 0: the derivative of s ↦ 1 − e^{−s} at 0.
    have hd : HasDerivAt (fun s : ℝ => 1 - Real.exp (-s)) 1 0 := by
      have h := ((hasDerivAt_neg (0 : ℝ)).exp).const_sub 1
      simpa using h
    have hslope : Tendsto (fun t : ℝ => t⁻¹ * (1 - Real.exp (-t))) (𝓝[≠] 0) (𝓝 1) := by
      have := hasDerivAt_iff_tendsto_slope_zero.mp hd
      simpa using this
    have hinv : Tendsto (fun t : ℝ => (t⁻¹ * (1 - Real.exp (-t)))⁻¹) (𝓝[≠] 0) (𝓝 1) := by
      simpa using hslope.inv₀ one_ne_zero
    have hsqrt : Tendsto Real.sqrt (𝓝[>] 0) (𝓝[≠] 0) := by
      refine tendsto_nhdsWithin_iff.mpr ⟨?_, ?_⟩
      · have := (Real.continuous_sqrt.tendsto 0).mono_left (nhdsWithin_le_nhds (s := Set.Ioi 0))
        simpa using this
      · filter_upwards [self_mem_nhdsWithin] with y hy
        exact (Real.sqrt_pos.mpr hy).ne'
    refine (hinv.comp hsqrt).congr' ?_
    filter_upwards [self_mem_nhdsWithin] with y hy
    simp only [Function.comp_apply, screenedNu]
    rw [mul_inv, inv_inv]
    ring

/-- `exp(−√y) < 1` for `y > 0`. -/
private theorem exp_neg_sqrt_lt_one {y : ℝ} (hy : 0 < y) : Real.exp (-Real.sqrt y) < 1 := by
  rw [Real.exp_lt_one_iff]
  exact neg_lt_zero.mpr (Real.sqrt_pos.mpr hy)

theorem screened_excess_eq (a₀ gbar : ℝ) (ha : 0 < a₀) (hg : 0 < gbar) :
    screenedG a₀ gbar - gbar
      = gbar * Real.exp (-Real.sqrt (gbar / a₀)) / (1 - Real.exp (-Real.sqrt (gbar / a₀))) := by
  have hne : 1 - Real.exp (-Real.sqrt (gbar / a₀)) ≠ 0 :=
    (sub_pos.mpr (exp_neg_sqrt_lt_one (div_pos hg ha))).ne'
  unfold screenedG
  field_simp
  ring

theorem screened_excess (a₀ : ℝ) (ha : 0 < a₀) :
    Tendsto (fun gbar => screenedG a₀ gbar - gbar) atTop (𝓝 0) := by
  have hs : Tendsto (fun g : ℝ => Real.sqrt (g / a₀)) atTop atTop :=
    Real.tendsto_sqrt_atTop.comp (tendsto_id.atTop_div_const ha)
  have h1 : Tendsto (fun g : ℝ => Real.sqrt (g / a₀) ^ 2 * Real.exp (-Real.sqrt (g / a₀))) atTop
      (𝓝 0) := (Real.tendsto_pow_mul_exp_neg_atTop_nhds_zero 2).comp hs
  have h2 : Tendsto (fun g : ℝ => Real.exp (-Real.sqrt (g / a₀))) atTop (𝓝 0) :=
    Real.tendsto_exp_neg_atTop_nhds_zero.comp hs
  have h3 : Tendsto (fun g : ℝ => a₀ * (Real.sqrt (g / a₀) ^ 2 * Real.exp (-Real.sqrt (g / a₀)))
      / (1 - Real.exp (-Real.sqrt (g / a₀)))) atTop (𝓝 (a₀ * 0 / (1 - 0))) :=
    (h1.const_mul a₀).div (tendsto_const_nhds.sub h2) (by norm_num)
  have h4 : a₀ * 0 / (1 - 0) = (0 : ℝ) := by norm_num
  rw [h4] at h3
  refine h3.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with g hg
  rw [screened_excess_eq a₀ g ha hg, Real.sq_sqrt (div_pos hg ha).le]
  congr 1
  field_simp

end Theories.ClaudeMedium
