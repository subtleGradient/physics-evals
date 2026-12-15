module

public import Mathlib

/-!
# The galactic response (fluid4d postulate P6)

Postulate P6 multiplies the Newtonian pull `g_N` of the visible matter by
`ν(y) = 1/(1 - e^{-√y})`, `y = g_N/a₀`, and ties `a₀` to the equilibrium tension `Λ`.
`modules/medium.py` implements `ν` (function `response`), `g = g_N ν(g_N/a₀)` (function
`boosted`), `g - g_N` (function `excess`) and the tie (`critical_acceleration`);
`modules/galaxies.py` and `modules/dynamics.py` apply them.  This file proves the properties of
`ν` that the README and those docstrings state, in a form that gives the size of the deviation
from each limit and not only the limit.

The form of `ν` and the tie are postulates of the model.  Nothing here derives them.
-/

@[expose] public section

namespace Fluid4D.Galaxies

open Real Filter Topology

/-- The response function of postulate P6 (`response` in `modules/medium.py`):
`ν(y) = 1/(1 - exp(-√y))`. -/
noncomputable def nu (y : ℝ) : ℝ := 1 / (1 - exp (-√y))

/-- Elementary facts about `1 - e^{-t}` for `t > 0`: it lies in `(0, 1)`, is below `t`, and
`t < (1 + t)(1 - e^{-t})`. -/
theorem one_sub_exp_neg_bounds (t : ℝ) (ht : 0 < t) :
    0 < 1 - exp (-t) ∧ 1 - exp (-t) < 1 ∧ 1 - exp (-t) < t ∧ t < (1 + t) * (1 - exp (-t)) := by
  have h1 : 0 < exp (-t) := exp_pos _
  have h2 : exp (-t) < 1 := by
    rw [← Real.exp_zero]
    exact Real.exp_lt_exp.mpr (by linarith)
  have h3 : -t + 1 < exp (-t) := add_one_lt_exp (neg_ne_zero.mpr ht.ne')
  have h4 : t + 1 < exp t := add_one_lt_exp ht.ne'
  have h5 : exp (-t) * exp t = 1 := by
    rw [← exp_add]
    simp
  refine ⟨by linarith, by linarith, by linarith, ?_⟩
  have h6 : (1 + t) * exp (-t) < 1 := by nlinarith
  nlinarith

/-- `√(g a) · √(g/a) = g` for positive `g`, `a`. -/
theorem sqrt_mul_sqrt_div (g a : ℝ) (hg : 0 < g) (ha : 0 < a) : √(g * a) * √(g / a) = g := by
  rw [← Real.sqrt_mul (by positivity)]
  rw [show g * a * (g / a) = g ^ 2 by field_simp]
  exact Real.sqrt_sq hg.le

/-! ## Properties of ν -/

/-- **The medium only adds to the attraction** (P6, "its phonons add to the attraction"):
`ν(y) > 1` for every `y > 0`. -/
theorem nu_gt_one (y : ℝ) (hy : 0 < y) : 1 < nu y := by
  obtain ⟨h1, h2, -, -⟩ := one_sub_exp_neg_bounds (√y) (Real.sqrt_pos.mpr hy)
  unfold nu
  rw [lt_div_iff₀ h1]
  linarith

/-- **The boost decreases with the Newtonian acceleration**: `ν` is strictly decreasing on
`y > 0`. -/
theorem nu_strictAntiOn : StrictAntiOn nu (Set.Ioi 0) := by
  intro x hx y _ hxy
  have hx0 : 0 < x := hx
  have hs : √x < √y := Real.sqrt_lt_sqrt hx0.le hxy
  have hdx := (one_sub_exp_neg_bounds (√x) (Real.sqrt_pos.mpr hx0)).1
  have he : exp (-√y) < exp (-√x) := exp_lt_exp.mpr (by linarith)
  unfold nu
  exact one_div_lt_one_div_of_lt hdx (by linarith)

/-- **Newtonian limit** (docstring of `response`: "1 for y >> 1 (Newton)"): `ν(y) → 1` as
`y → ∞`. -/
theorem nu_tendsto_one_atTop : Tendsto nu atTop (𝓝 1) := by
  have h1 : Tendsto (fun y : ℝ => √y) atTop atTop := Real.tendsto_sqrt_atTop
  have h2 : Tendsto (fun y : ℝ => exp (-√y)) atTop (𝓝 0) :=
    Real.tendsto_exp_neg_atTop_nhds_zero.comp h1
  have h3 : Tendsto (fun y : ℝ => 1 / (1 - exp (-√y))) atTop (𝓝 (1 / (1 - 0))) :=
    Tendsto.div tendsto_const_nhds (tendsto_const_nhds.sub h2) (by norm_num)
  have e : nu = fun y : ℝ => 1 / (1 - exp (-√y)) := by
    funext y
    rfl
  rw [e]
  simpa using h3

/-- **Both limits with their error**: for every `y > 0`, `1 < √y ν(y) < 1 + √y`.  The lower bound
is the deep regime; the upper bound says `ν(y) < 1 + 1/√y`. -/
theorem sqrt_mul_nu_bounds (y : ℝ) (hy : 0 < y) : 1 < √y * nu y ∧ √y * nu y < 1 + √y := by
  obtain ⟨h1, -, h3, h4⟩ := one_sub_exp_neg_bounds (√y) (Real.sqrt_pos.mpr hy)
  unfold nu
  rw [mul_one_div]
  exact ⟨(one_lt_div h1).mpr h3, (div_lt_iff₀ h1).mpr h4⟩

/-- **Deep regime** (docstring of `response`: "y^-1/2 for y << 1 (scale-free)"):
`√y ν(y) → 1` as `y → 0⁺`. -/
theorem sqrt_mul_nu_tendsto_one : Tendsto (fun y : ℝ => √y * nu y) (𝓝[>] 0) (𝓝 1) := by
  have hup : Tendsto (fun y : ℝ => 1 + √y) (𝓝[>] 0) (𝓝 1) := by
    have h : Tendsto (fun y : ℝ => 1 + √y) (𝓝 0) (𝓝 (1 + √0)) :=
      (continuous_const.add Real.continuous_sqrt).tendsto 0
    simpa using h.mono_left nhdsWithin_le_nhds
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hup ?_ ?_
  · filter_upwards [self_mem_nhdsWithin] with y hy using (sqrt_mul_nu_bounds y hy).1.le
  · filter_upwards [self_mem_nhdsWithin] with y hy using (sqrt_mul_nu_bounds y hy).2.le

/-! ## The acceleration law -/

/-- **The acceleration law between its two limits** (`boosted` in `modules/medium.py`; README
row P6).  With `g = g_N ν(g_N/a₀)`, for every `g_N > 0` and `a₀ > 0`:
`g > g_N` (more than Newton), `g > √(g_N a₀)` (more than the deep-regime law), and
`g < g_N + √(g_N a₀)` (less than their sum). -/
theorem boosted_bounds (gN a₀ : ℝ) (hg : 0 < gN) (ha : 0 < a₀) :
    gN < gN * nu (gN / a₀) ∧ √(gN * a₀) < gN * nu (gN / a₀) ∧
      gN * nu (gN / a₀) < gN + √(gN * a₀) := by
  have hy : 0 < gN / a₀ := div_pos hg ha
  have key := sqrt_mul_sqrt_div gN a₀ hg ha
  obtain ⟨b1, b2⟩ := sqrt_mul_nu_bounds _ hy
  have n1 := nu_gt_one _ hy
  have hs : 0 < √(gN * a₀) := Real.sqrt_pos.mpr (mul_pos hg ha)
  have e : gN * nu (gN / a₀) = √(gN * a₀) * (√(gN / a₀) * nu (gN / a₀)) := by
    rw [← mul_assoc, key]
  refine ⟨by nlinarith, ?_, ?_⟩
  · rw [e]
    nlinarith
  · rw [e]
    calc √(gN * a₀) * (√(gN / a₀) * nu (gN / a₀)) < √(gN * a₀) * (1 + √(gN / a₀)) :=
          mul_lt_mul_of_pos_left b2 hs
      _ = gN + √(gN * a₀) := by rw [mul_add, key]; ring

/-- **The excess over Newton where Newton is strong** (`excess` in `modules/medium.py`;
`anomalous_acceleration` in `modules/dynamics.py`: "its critical response pulls, by
g_N exp(-sqrt(g_N / a0)) well inside the crossover").  Exactly,
`g - g_N = g_N e^{-√y}/(1 - e^{-√y})` with `y = g_N/a₀`, and this lies between `g_N e^{-√y}` and
`g_N e^{-√y} (1 + 1/√y)`. -/
theorem excess_over_newton (gN a₀ : ℝ) (hg : 0 < gN) (ha : 0 < a₀) :
    gN * nu (gN / a₀) - gN = gN * exp (-√(gN / a₀)) / (1 - exp (-√(gN / a₀))) ∧
      gN * exp (-√(gN / a₀)) < gN * nu (gN / a₀) - gN ∧
      gN * nu (gN / a₀) - gN < gN * exp (-√(gN / a₀)) * (1 + 1 / √(gN / a₀)) := by
  have hy : 0 < gN / a₀ := div_pos hg ha
  obtain ⟨h1, -, -, h4⟩ := one_sub_exp_neg_bounds (√(gN / a₀)) (Real.sqrt_pos.mpr hy)
  have ht := Real.sqrt_pos.mpr hy
  unfold nu
  generalize √(gN / a₀) = t at *
  have he : 0 < exp (-t) := exp_pos _
  generalize exp (-t) = e at *
  have e1 : gN * (1 / (1 - e)) - gN = gN * e / (1 - e) := by
    have := h1.ne'
    field_simp
    ring
  have hge : 0 < gN * e := mul_pos hg he
  refine ⟨e1, ?_, ?_⟩
  · rw [e1, lt_div_iff₀ h1]
    nlinarith
  · rw [e1, div_lt_iff₀ h1]
    have h5 : 1 < (1 + 1 / t) * (1 - e) := by
      rw [show (1 + 1 / t) * (1 - e) = (1 + t) * (1 - e) / t by field_simp; ring, lt_div_iff₀ ht]
      linarith
    nlinarith

/-- **Deep-regime law** (README P6, "critical response at low stress"): the ratio of the
model's acceleration to `√(g_N a₀)` tends to `1` as `g_N → 0⁺` at fixed `a₀ > 0`. -/
theorem boosted_deep_regime (a₀ : ℝ) (ha : 0 < a₀) :
    Tendsto (fun gN : ℝ => gN * nu (gN / a₀) / √(gN * a₀)) (𝓝[>] 0) (𝓝 1) := by
  have hcomp : Tendsto (fun g : ℝ => g / a₀) (𝓝[>] 0) (𝓝[>] 0) := by
    refine tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within _ ?_ ?_
    · have h : Tendsto (fun g : ℝ => g / a₀) (𝓝 0) (𝓝 (0 / a₀)) :=
        (continuous_id.div_const a₀).tendsto 0
      simpa using h.mono_left nhdsWithin_le_nhds
    · filter_upwards [self_mem_nhdsWithin] with g hg using div_pos hg ha
  refine (sqrt_mul_nu_tendsto_one.comp hcomp).congr' ?_
  filter_upwards [self_mem_nhdsWithin] with g hg
  have hg0 : 0 < g := hg
  have key := sqrt_mul_sqrt_div g a₀ hg0 ha
  have hs : √(g * a₀) ≠ 0 := (Real.sqrt_pos.mpr (mul_pos hg0 ha)).ne'
  simp only [Function.comp]
  rw [eq_div_iff hs]
  calc √(g / a₀) * nu (g / a₀) * √(g * a₀) = √(g * a₀) * √(g / a₀) * nu (g / a₀) := by ring
    _ = g * nu (g / a₀) := by rw [key]

/-- **Rotation speed around a point mass** (README row P6, "the baryonic Tully–Fisher relation";
`tully_fisher` in `modules/galaxies.py` evaluates the same law at a finite radius).  For a point
mass `μ = G M`, `g_N = μ/r²` and the circular speed obeys `v² = r g`.  At every radius
`√(μ a₀) < v² < √(μ a₀) + μ/r`: the speed squared exceeds its asymptotic value by less than the
Newtonian `v_N² = μ/r`. -/
theorem rotation_speed_bounds (μ a₀ r : ℝ) (hμ : 0 < μ) (ha : 0 < a₀) (hr : 0 < r) :
    √(μ * a₀) < r * (μ / r ^ 2 * nu (μ / r ^ 2 / a₀)) ∧
      r * (μ / r ^ 2 * nu (μ / r ^ 2 / a₀)) < √(μ * a₀) + μ / r := by
  have hg : 0 < μ / r ^ 2 := by positivity
  obtain ⟨-, b1, b2⟩ := boosted_bounds (μ / r ^ 2) a₀ hg ha
  have e1 : r * √(μ / r ^ 2 * a₀) = √(μ * a₀) := by
    rw [show μ / r ^ 2 * a₀ = μ * a₀ / r ^ 2 by ring, Real.sqrt_div (by positivity),
      Real.sqrt_sq hr.le]
    field_simp
  have e2 : r * (μ / r ^ 2) = μ / r := by field_simp
  constructor
  · calc √(μ * a₀) = r * √(μ / r ^ 2 * a₀) := e1.symm
      _ < r * (μ / r ^ 2 * nu (μ / r ^ 2 / a₀)) := mul_lt_mul_of_pos_left b1 hr
  · calc r * (μ / r ^ 2 * nu (μ / r ^ 2 / a₀)) < r * (μ / r ^ 2 + √(μ / r ^ 2 * a₀)) :=
          mul_lt_mul_of_pos_left b2 hr
      _ = √(μ * a₀) + μ / r := by rw [mul_add, e1, e2]; ring

/-- **Baryonic Tully–Fisher relation** (README row P6): far from a point mass the rotation curve is flat, with `v⁴ → G M a₀` as `r → ∞`. -/
theorem tully_fisher (μ a₀ : ℝ) (hμ : 0 < μ) (ha : 0 < a₀) :
    Tendsto (fun r : ℝ => (r * (μ / r ^ 2 * nu (μ / r ^ 2 / a₀))) ^ 2) atTop (𝓝 (μ * a₀)) := by
  have hup : Tendsto (fun r : ℝ => √(μ * a₀) + μ / r) atTop (𝓝 (√(μ * a₀) + 0)) :=
    tendsto_const_nhds.add (tendsto_const_nhds.div_atTop tendsto_id)
  rw [add_zero] at hup
  have h1 : Tendsto (fun r : ℝ => r * (μ / r ^ 2 * nu (μ / r ^ 2 / a₀))) atTop (𝓝 (√(μ * a₀))) := by
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hup ?_ ?_
    · filter_upwards [eventually_gt_atTop (0 : ℝ)] with r hr
        using (rotation_speed_bounds μ a₀ r hμ ha hr).1.le
    · filter_upwards [eventually_gt_atTop (0 : ℝ)] with r hr
        using (rotation_speed_bounds μ a₀ r hμ ha hr).2.le
  have h2 := h1.pow 2
  rwa [Real.sq_sqrt (mul_pos hμ ha).le] at h2

/-! ## The tie of a₀ to Λ -/

/-- **The critical acceleration in terms of the two fitted numbers** (P6,
"a₀ = c²√(Λ/3)/2π"; `critical_acceleration` and `equilibrium_tension` in `modules/medium.py`):
with `Λ = 3 (1 - Ω_m) H₀²/c²` the tie gives `a₀ = c H₀ √(1 - Ω_m)/(2π)`.  Hypotheses: `c > 0`,
`H₀ ≥ 0`.  (`Ω_m ≤ 1` is needed for the physics, not for the identity.) -/
theorem critical_acceleration_tie (c H₀ Ωm Λ a₀ : ℝ) (hc : 0 < c) (hH : 0 ≤ H₀)
    (hΛ : Λ = 3 * (1 - Ωm) * H₀ ^ 2 / c ^ 2) (ha : a₀ = c ^ 2 * √(Λ / 3) / (2 * π)) :
    a₀ = c * H₀ * √(1 - Ωm) / (2 * π) := by
  have e : Λ / 3 = (1 - Ωm) * (H₀ / c) ^ 2 := by
    rw [hΛ]
    field_simp
  rw [ha, e, Real.sqrt_mul' _ (sq_nonneg _), Real.sqrt_sq (div_nonneg hH hc.le)]
  field_simp

/-- **The factor between the two forms of the tie** (P6: "written with the medium's equilibrium
tension instead of the Hubble rate (a factor √(1 − Ω_m) = 0.84)").  For the fitted
`Ω_m = 0.295` of `observables.d/cosmology.yaml`, `0.839 < √(1 - Ω_m) < 0.840`. -/
theorem tie_factor_value : (0.839 : ℝ) < √(1 - 0.295) ∧ √(1 - 0.295) < (0.840 : ℝ) := by
  constructor
  · rw [Real.lt_sqrt (by norm_num)]
    norm_num
  · rw [Real.sqrt_lt' (by norm_num)]
    norm_num

end Fluid4D.Galaxies
