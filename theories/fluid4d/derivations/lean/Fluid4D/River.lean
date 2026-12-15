module

public import Mathlib

/-!
# The river geometry (fluid3d-sink S2–S4, fluid3d-river R1)

The two three-dimensional drafts describe gravity as a steady radial inflow of speed
`v(r) = √(2GM/r)`.  This file checks the algebra and calculus those READMEs rely on:

* the acoustic line element of a radial inflow is, after a shift of the time coordinate,
  diagonal, and for `v² = 2GM/r` it is the Schwarzschild line element (`t`–`r` part);
* the shift that does this is unique (and has the sign that belongs to an *in*flow);
* light moves at `c` relative to the fluid; outgoing light stalls where `v = c`;
* the inflow gives bodies carried by it Newton's acceleration `-GM/r²`;
* the same inflow has non-zero divergence: it does not conserve a fluid of uniform density.

Everything is over `ℝ`.  `μ` stands for the product `G M`.
-/

@[expose] public section

namespace Fluid4D.River

open Real Filter Topology

/-! ## The line element -/

/-- **Painlevé–Gullstrand to static form** (fluid3d-sink README, row "light deflection, Shapiro
delay, black-hole shadow"; fluid3d-river README, row "perihelion, ..."): the acoustic line element
of a radial *inflow* of speed `v`, `-c² dT² + (dr + v dT)²`, becomes diagonal under
`dT = dt + v/(c² - v²) dr`.  Stated as an identity of quadratic forms in `(dt, dr)`, valid
wherever `v² ≠ c²`.  The angular part `r² dΩ²` is not touched by the substitution and is omitted.
The coefficient `v/(c² - v²)` depends on `r` only, so the one-form is exact; that remark is not
formalized. -/
theorem river_form_diagonal (c v dt dr : ℝ) (h : c ^ 2 - v ^ 2 ≠ 0) :
    -c ^ 2 * (dt + v / (c ^ 2 - v ^ 2) * dr) ^ 2 + (dr + v * (dt + v / (c ^ 2 - v ^ 2) * dr)) ^ 2
      = -(c ^ 2 - v ^ 2) * dt ^ 2 + c ^ 2 / (c ^ 2 - v ^ 2) * dr ^ 2 := by
  field_simp
  ring

/-- **The time shift is forced, sign included.**  If `dT = dt + α dr` turns the inflow form
`-c² dT² + (dr + v dT)²` into *any* diagonal form `A dt² + B dr²`, then `α = v/(c² - v²)`,
`A = -(c² - v²)` and `B = c²/(c² - v²)`.  In particular `α = -v/(c² - v²)` (the shift that
belongs to an outflow `(dr - v dT)²`) does not diagonalize the inflow form unless `v = 0`. -/
theorem river_shift_unique (c v α A B : ℝ) (h : c ^ 2 - v ^ 2 ≠ 0)
    (hdiag : ∀ dt dr : ℝ,
      -c ^ 2 * (dt + α * dr) ^ 2 + (dr + v * (dt + α * dr)) ^ 2 = A * dt ^ 2 + B * dr ^ 2) :
    α = v / (c ^ 2 - v ^ 2) ∧ A = -(c ^ 2 - v ^ 2) ∧ B = c ^ 2 / (c ^ 2 - v ^ 2) := by
  have h10 := hdiag 1 0
  have h01 := hdiag 0 1
  have h11 := hdiag 1 1
  have hA : A = -(c ^ 2 - v ^ 2) := by linarith
  have hα : α * (c ^ 2 - v ^ 2) = v := by nlinarith
  have hα' : α = v / (c ^ 2 - v ^ 2) := by
    field_simp
    linarith
  refine ⟨hα', hA, ?_⟩
  have hB : B = -c ^ 2 * α ^ 2 + (1 + v * α) ^ 2 := by linarith
  rw [hB, hα']
  field_simp
  ring

/-- The shift with the opposite sign fails for a flow that moves: with `dT = dt - v/(c² - v²) dr`
the inflow form keeps a cross term. -/
theorem river_wrong_sign_not_diagonal (c v A B : ℝ) (h : c ^ 2 - v ^ 2 ≠ 0) (hv : v ≠ 0) :
    ¬ ∀ dt dr : ℝ,
      -c ^ 2 * (dt + -(v / (c ^ 2 - v ^ 2)) * dr) ^ 2
          + (dr + v * (dt + -(v / (c ^ 2 - v ^ 2)) * dr)) ^ 2 = A * dt ^ 2 + B * dr ^ 2 := by
  intro hdiag
  have hα := (river_shift_unique c v (-(v / (c ^ 2 - v ^ 2))) A B h hdiag).1
  have : v / (c ^ 2 - v ^ 2) = 0 := by linarith
  rcases div_eq_zero_iff.mp this with h0 | h0
  · exact hv h0
  · exact h h0

/-- **The inflow at escape speed is the Schwarzschild geometry** (same README rows).  With
`v = √(2GM/r)` and `dT = dt + v/(c² - v²) dr`, the river form `-c² dT² + (dr + v dT)²` equals
`-(1 - 2GM/(r c²)) c² dt² + dr²/(1 - 2GM/(r c²))`.  Hypotheses: `c > 0`, `r > 0`, `GM ≥ 0`, and
`r` is not the horizon radius `2GM/c²`. -/
theorem river_is_schwarzschild (c G M r v dt dr dT : ℝ) (hc : 0 < c) (hr : 0 < r)
    (hM : 0 ≤ G * M) (hhor : r ≠ 2 * G * M / c ^ 2)
    (hv : v = √(2 * G * M / r)) (hT : dT = dt + v / (c ^ 2 - v ^ 2) * dr) :
    -c ^ 2 * dT ^ 2 + (dr + v * dT) ^ 2
      = -(1 - 2 * G * M / (r * c ^ 2)) * c ^ 2 * dt ^ 2 + dr ^ 2 / (1 - 2 * G * M / (r * c ^ 2)) := by
  have hv2 : v ^ 2 = 2 * G * M / r := by
    rw [hv, Real.sq_sqrt]
    have : 0 ≤ 2 * (G * M) / r := div_nonneg (by linarith) hr.le
    simpa [mul_assoc] using this
  have hc2 : c ^ 2 ≠ 0 := by positivity
  have hne : c ^ 2 - v ^ 2 ≠ 0 := by
    rw [hv2]
    intro h0
    apply hhor
    field_simp
    field_simp at h0
    linarith
  have hne' : 1 - 2 * G * M / (r * c ^ 2) ≠ 0 := by
    intro h0
    apply hne
    rw [hv2]
    field_simp
    field_simp at h0
    linarith
  rw [hT, river_form_diagonal c v dt dr hne]
  have e1 : c ^ 2 - v ^ 2 = (1 - 2 * G * M / (r * c ^ 2)) * c ^ 2 := by
    rw [hv2]
    field_simp
  rw [e1]
  field_simp

/-- **Light moves at `c` relative to the fluid** (fluid3d-sink S4).  The river form vanishes on
exactly two radial directions, `dr/dT = c - v` (outgoing) and `dr/dT = -(c + v)` (ingoing). -/
theorem river_null_rays (c v dT dr : ℝ) :
    -c ^ 2 * dT ^ 2 + (dr + v * dT) ^ 2 = 0 ↔ dr = (c - v) * dT ∨ dr = -(c + v) * dT := by
  have key : -c ^ 2 * dT ^ 2 + (dr + v * dT) ^ 2 = 0 ↔ (dr + v * dT) ^ 2 = (c * dT) ^ 2 := by
    constructor <;> intro h <;> nlinarith
  rw [key, sq_eq_sq_iff_eq_or_eq_neg]
  constructor <;> rintro (h | h)
  · left; linarith
  · right; linarith
  · left; linarith
  · right; linarith

/-- **Horizon.**  The inflow `√(2GM/r)` reaches the wave speed `c` exactly at `r = 2GM/c²`; by
`river_null_rays` outgoing light stands still there. -/
theorem inflow_reaches_c_at_horizon (c μ r : ℝ) (hc : 0 < c) (hr : 0 < r) (hμ : 0 ≤ μ) :
    √(2 * μ / r) = c ↔ r = 2 * μ / c ^ 2 := by
  have h0 : 0 ≤ 2 * μ / r := by positivity
  rw [Real.sqrt_eq_iff_eq_sq h0 hc.le]
  have hc2 : c ^ 2 ≠ 0 := by positivity
  constructor <;> intro h
  · field_simp
    field_simp at h
    linarith
  · have hμ' : μ ≠ 0 := by
      rintro rfl
      simp at h
      exact hr.ne' h
    rw [h]
    field_simp

/-! ## The inflow as a velocity field -/

/-- Derivative of the inflow speed `v(r) = √(2μ/r)`: `v'(r) = -μ / (r² v(r))`. -/
theorem inflow_hasDerivAt (μ r : ℝ) (hμ : 0 < μ) (hr : 0 < r) :
    HasDerivAt (fun s : ℝ => √(2 * μ / s)) (-(μ / (r ^ 2 * √(2 * μ / r)))) r := by
  have hpos : 0 < 2 * μ / r := by positivity
  have h1 : HasDerivAt (fun s : ℝ => 2 * μ / s) (2 * μ * -(r ^ 2)⁻¹) r := by
    simpa [div_eq_mul_inv] using HasDerivAt.const_mul (2 * μ) (hasDerivAt_inv hr.ne')
  have h2 := HasDerivAt.sqrt h1 hpos.ne'
  refine h2.congr_deriv ?_
  have hs : √(2 * μ / r) ≠ 0 := (Real.sqrt_pos.mpr hpos).ne'
  field_simp

/-- **The inflow is free fall from rest at infinity** (fluid3d-sink S2): kinetic plus potential
energy per unit mass is zero at every radius, and the speed tends to zero far away. -/
theorem inflow_is_free_fall_from_rest (μ : ℝ) (hμ : 0 < μ) :
    (∀ r : ℝ, 0 < r → √(2 * μ / r) ^ 2 / 2 - μ / r = 0) ∧
      Tendsto (fun r : ℝ => √(2 * μ / r)) atTop (𝓝 0) := by
  constructor
  · intro r hr
    rw [Real.sq_sqrt (by positivity)]
    field_simp
    ring
  · have h1 : Tendsto (fun r : ℝ => 2 * μ / r) atTop (𝓝 0) :=
      tendsto_const_nhds.div_atTop tendsto_id
    have h2 := (Real.continuous_sqrt.tendsto 0).comp h1
    simpa [Function.comp_def] using h2

/-- **The inflow reproduces Newton** (fluid3d-sink S3): a body carried by the steady flow
`-v(r) r̂`, `v = √(2GM/r)`, has radial acceleration `(v·∇)v = v dv/dr = -GM/r²`. -/
theorem inflow_acceleration_is_newton (μ r : ℝ) (hμ : 0 < μ) (hr : 0 < r) :
    √(2 * μ / r) * deriv (fun s : ℝ => √(2 * μ / s)) r = -(μ / r ^ 2) := by
  rw [(inflow_hasDerivAt μ r hμ hr).deriv]
  have hs : √(2 * μ / r) ≠ 0 := (Real.sqrt_pos.mpr (by positivity)).ne'
  field_simp

/-- Derivative of the flux per steradian `r² v(r)` of the inflow: `(3/2) r v(r)`. -/
theorem inflow_flux_hasDerivAt (μ r : ℝ) (hμ : 0 < μ) (hr : 0 < r) :
    HasDerivAt (fun s : ℝ => s ^ 2 * √(2 * μ / s)) (3 / 2 * r * √(2 * μ / r)) r := by
  have h1 : HasDerivAt (fun s : ℝ => s ^ 2) (2 * r) r := by
    simpa using hasDerivAt_pow 2 r
  have h2 := HasDerivAt.mul h1 (inflow_hasDerivAt μ r hμ hr)
  refine h2.congr_deriv ?_
  have hpos : 0 < 2 * μ / r := by positivity
  have hs : √(2 * μ / r) ≠ 0 := (Real.sqrt_pos.mpr hpos).ne'
  have hsq : √(2 * μ / r) ^ 2 = 2 * μ / r := Real.sq_sqrt hpos.le
  field_simp
  field_simp at hsq
  linarith

/-- **The inflow does not conserve a fluid of uniform density** (fluid3d-river README, "Two
defects no eval is needed to see"; fluid4d README, lineage table).  The divergence of the
velocity field `-v(r) r̂` is `-(1/r²) d(r² v)/dr = -(3/2) v/r`, strictly negative at every
`r > 0`: fluid is compressed everywhere, not only at the mass.

The README says "does not conserve the fluid".  That needs the density to be uniform, which the
README does not state; see `steady_density_of_inflow` for the non-uniform density that would make
the same inflow conserve mass. -/
theorem inflow_divergence_negative (μ r : ℝ) (hμ : 0 < μ) (hr : 0 < r) :
    -(1 / r ^ 2) * deriv (fun s : ℝ => s ^ 2 * √(2 * μ / s)) r = -(3 / 2) * √(2 * μ / r) / r ∧
      -(1 / r ^ 2) * deriv (fun s : ℝ => s ^ 2 * √(2 * μ / s)) r < 0 := by
  rw [(inflow_flux_hasDerivAt μ r hμ hr).deriv]
  have hs : 0 < √(2 * μ / r) := Real.sqrt_pos.mpr (by positivity)
  have e : -(1 / r ^ 2) * (3 / 2 * r * √(2 * μ / r)) = -(3 / 2) * √(2 * μ / r) / r := by
    field_simp
  refine ⟨e, ?_⟩
  rw [e]
  exact div_neg_of_neg_of_pos (mul_neg_of_neg_of_pos (by norm_num) hs) hr

/-- The density a steady inflow `√(2μ/r)` would need in order to conserve mass: the flux
`ρ r² v` through every sphere is the same only if `ρ r^{3/2}` is constant, i.e. `ρ ∝ r^{-3/2}`.
(Not used by any README; it states what "does not conserve the fluid" leaves out.) -/
theorem steady_density_of_inflow (μ r r₀ ρ ρ₀ : ℝ) (hμ : 0 < μ) (hr : 0 < r) (hr₀ : 0 < r₀)
    (hflux : ρ * r ^ 2 * √(2 * μ / r) = ρ₀ * r₀ ^ 2 * √(2 * μ / r₀)) :
    ρ * (r * √r) = ρ₀ * (r₀ * √r₀) := by
  have key : ∀ s : ℝ, 0 < s → s ^ 2 * √(2 * μ / s) = √(2 * μ) * (s * √s) := by
    intro s hs
    have hss : √s ≠ 0 := (Real.sqrt_pos.mpr hs).ne'
    rw [Real.sqrt_div (by positivity)]
    field_simp
    rw [Real.sq_sqrt hs.le]
  have h2 : 0 < √(2 * μ) := Real.sqrt_pos.mpr (by positivity)
  have h3 : √(2 * μ) * (ρ * (r * √r)) = √(2 * μ) * (ρ₀ * (r₀ * √r₀)) := by
    calc √(2 * μ) * (ρ * (r * √r)) = ρ * (r ^ 2 * √(2 * μ / r)) := by rw [key r hr]; ring
      _ = ρ₀ * (r₀ ^ 2 * √(2 * μ / r₀)) := by linarith
      _ = √(2 * μ) * (ρ₀ * (r₀ * √r₀)) := by rw [key r₀ hr₀]; ring
  exact mul_left_cancel₀ h2.ne' h3

end Fluid4D.River
