module

public import Mathlib

/-!
# One conserved fluid as Λ plus matter (fluid4d postulate P5)

Postulate P5 gives the medium a phase with a shift symmetry and an excitation pressure `P(X)`
with an equilibrium `P'(X₀) = 0`.  The README claims (row P5 of "What follows") that near
equilibrium the energy density is `ρ_Λ + ρ_m a⁻³`, and `modules/cosmology.py` uses
`E(z)² = Ω_m (1+z)³ + 1 - Ω_m`.  The formulas are listed in the docstring of
`derivations/02_one_fluid_lambda_plus_matter.py`; this file proves them for the quadratic
expansion `P(X) = P₀ + P₂ (X - X₀)²` with `X = X₀ (1 + ε)`.

**Exact** (no approximation): energy density, pressure, both sound-speed formulas, the form of
the conservation law, and a two-sided bound on the excitation energy.
**Leading order**: "the excitation scales as `a⁻³`" is the statement that the bound's two sides
differ by the factor `1 + ε/4`; see `excitation_scales_as_matter`.

**Taken as input, not formalized**: that the conserved charge density of the shift symmetry in a
Friedmann universe is `P'(X) √X` (so that `P'(X) √X a³` is constant), that `ρ = 2 X P' - P` is the
energy density of the field, and that `c_s² = P'/(P' + 2 X P'')` is its sound speed.  These are the
standard k-essence formulas (Scherrer 2004); only what follows from them is checked here.
-/

@[expose] public section

namespace Fluid4D.OneFluid

open Real Filter Topology

/-- The excitation pressure of postulate P5, expanded to second order about its equilibrium
`X₀`: `P(X) = P₀ + P₂ (X - X₀)²`. -/
def pressure (P₀ P₂ X₀ X : ℝ) : ℝ := P₀ + P₂ * (X - X₀) ^ 2

/-- `P'(X) = 2 P₂ (X - X₀)`. -/
theorem pressure_hasDerivAt (P₀ P₂ X₀ X : ℝ) :
    HasDerivAt (pressure P₀ P₂ X₀) (2 * P₂ * (X - X₀)) X := by
  have h1 : HasDerivAt (fun X : ℝ => X - X₀) 1 X := HasDerivAt.sub_const X₀ (hasDerivAt_id X)
  have h2 : HasDerivAt (fun X : ℝ => P₀ + P₂ * ((X - X₀) * (X - X₀)))
      (P₂ * (1 * (X - X₀) + (X - X₀) * 1)) X :=
    HasDerivAt.const_add P₀ (HasDerivAt.const_mul P₂ (HasDerivAt.mul h1 h1))
  have e : pressure P₀ P₂ X₀ = fun X : ℝ => P₀ + P₂ * ((X - X₀) * (X - X₀)) := by
    funext X
    unfold pressure
    ring
  rw [e]
  exact h2.congr_deriv (by ring)

theorem deriv_pressure (P₀ P₂ X₀ X : ℝ) : deriv (pressure P₀ P₂ X₀) X = 2 * P₂ * (X - X₀) :=
  (pressure_hasDerivAt P₀ P₂ X₀ X).deriv

/-- `P''(X) = 2 P₂`. -/
theorem deriv_deriv_pressure (P₀ P₂ X₀ X : ℝ) : deriv (deriv (pressure P₀ P₂ X₀)) X = 2 * P₂ := by
  have e : deriv (pressure P₀ P₂ X₀) = fun X : ℝ => 2 * P₂ * (X - X₀) := by
    funext X
    exact deriv_pressure P₀ P₂ X₀ X
  rw [e]
  have h1 : HasDerivAt (fun X : ℝ => X - X₀) 1 X := HasDerivAt.sub_const X₀ (hasDerivAt_id X)
  have h2 := HasDerivAt.const_mul (2 * P₂) h1
  simp

/-! ## Exact statements -/

/-- **Equilibrium** (P5: "with an equilibrium `P'(X₀) = 0`"): the quadratic pressure has its
stationary point at `X₀`. -/
theorem equilibrium (P₀ P₂ X₀ : ℝ) : deriv (pressure P₀ P₂ X₀) X₀ = 0 := by
  rw [deriv_pressure]
  ring

/-- **Energy density** (script docstring, line "energy density"): with `X = X₀ (1 + ε)`,
`ρ = 2 X P'(X) - P(X) = -P₀ + P₂ X₀² (4 ε + 3 ε²)`.  Exact. -/
theorem energy_density (P₀ P₂ X₀ ε : ℝ) :
    2 * (X₀ * (1 + ε)) * deriv (pressure P₀ P₂ X₀) (X₀ * (1 + ε)) - pressure P₀ P₂ X₀ (X₀ * (1 + ε))
      = -P₀ + P₂ * X₀ ^ 2 * (4 * ε + 3 * ε ^ 2) := by
  rw [deriv_pressure]
  unfold pressure
  ring

/-- **Pressure** (script docstring, line "pressure"): `p = P(X) = P₀ + P₂ X₀² ε²`.  Exact. -/
theorem pressure_near_equilibrium (P₀ P₂ X₀ ε : ℝ) :
    pressure P₀ P₂ X₀ (X₀ * (1 + ε)) = P₀ + P₂ * X₀ ^ 2 * ε ^ 2 := by
  unfold pressure
  ring

/-- **The ground state is a cosmological constant** (README row P5, "ρ_Λ"; row P2, "the ground
state has stress proportional to the metric"): at `X = X₀` the fluid has `ρ = -P₀` and `p = P₀`,
hence `ρ + p = 0`.  A positive `ρ_Λ` needs `P₀ < 0`. -/
theorem ground_state_is_lambda (P₀ P₂ X₀ : ℝ) :
    2 * X₀ * deriv (pressure P₀ P₂ X₀) X₀ - pressure P₀ P₂ X₀ X₀ = -P₀ ∧
      pressure P₀ P₂ X₀ X₀ = P₀ := by
  rw [deriv_pressure]
  unfold pressure
  constructor <;> ring

/-- **Sound speed** (script docstring, line "sound speed"; README "Honest accounting", "a small
sound speed in the dark component"): `c_s² = P'/(P' + 2 X P'') = ε/(2 + 3 ε)`.  Exact; needs
`P₂ ≠ 0` and `X₀ ≠ 0`. -/
theorem sound_speed (P₀ P₂ X₀ ε : ℝ) (hP₂ : P₂ ≠ 0) (hX₀ : X₀ ≠ 0) :
    deriv (pressure P₀ P₂ X₀) (X₀ * (1 + ε))
        / (deriv (pressure P₀ P₂ X₀) (X₀ * (1 + ε))
            + 2 * (X₀ * (1 + ε)) * deriv (deriv (pressure P₀ P₂ X₀)) (X₀ * (1 + ε)))
      = ε / (2 + 3 * ε) := by
  rw [deriv_pressure, deriv_deriv_pressure]
  have h : 2 * P₂ * X₀ ≠ 0 := mul_ne_zero (mul_ne_zero two_ne_zero hP₂) hX₀
  rw [show 2 * P₂ * (X₀ * (1 + ε) - X₀) = 2 * P₂ * X₀ * ε by ring,
    show 2 * P₂ * X₀ * ε + 2 * (X₀ * (1 + ε)) * (2 * P₂) = 2 * P₂ * X₀ * (2 + 3 * ε) by ring,
    mul_div_mul_left _ _ h]

/-- **The same sound speed is `dp/dρ`**: differentiating the exact `p(ε)` and `ρ(ε)` of
`pressure_near_equilibrium` and `energy_density` along the family gives `ε/(2 + 3 ε)` again.
This is a consistency check of the formula quoted in the script, not an independent derivation
of it. -/
theorem sound_speed_is_dp_drho (P₀ P₂ X₀ ε : ℝ) (hP₂ : P₂ ≠ 0) (hX₀ : X₀ ≠ 0) :
    deriv (fun e : ℝ => pressure P₀ P₂ X₀ (X₀ * (1 + e))) ε
        / deriv (fun e : ℝ => 2 * (X₀ * (1 + e)) * deriv (pressure P₀ P₂ X₀) (X₀ * (1 + e))
            - pressure P₀ P₂ X₀ (X₀ * (1 + e))) ε
      = ε / (2 + 3 * ε) := by
  have hp : (fun e : ℝ => pressure P₀ P₂ X₀ (X₀ * (1 + e)))
      = fun e : ℝ => P₀ + P₂ * X₀ ^ 2 * (e * e) := by
    funext e
    rw [pressure_near_equilibrium]
    ring
  have hρ : (fun e : ℝ => 2 * (X₀ * (1 + e)) * deriv (pressure P₀ P₂ X₀) (X₀ * (1 + e))
      - pressure P₀ P₂ X₀ (X₀ * (1 + e)))
      = fun e : ℝ => -P₀ + P₂ * X₀ ^ 2 * (4 * e + 3 * (e * e)) := by
    funext e
    rw [energy_density]
    ring
  have hid : HasDerivAt (fun e : ℝ => e) 1 ε := hasDerivAt_id ε
  have hsq : HasDerivAt (fun e : ℝ => e * e) (1 * ε + ε * 1) ε := HasDerivAt.mul hid hid
  have dp : HasDerivAt (fun e : ℝ => P₀ + P₂ * X₀ ^ 2 * (e * e))
      (P₂ * X₀ ^ 2 * (1 * ε + ε * 1)) ε :=
    HasDerivAt.const_add P₀ (HasDerivAt.const_mul (P₂ * X₀ ^ 2) hsq)
  have dρ : HasDerivAt (fun e : ℝ => -P₀ + P₂ * X₀ ^ 2 * (4 * e + 3 * (e * e)))
      (P₂ * X₀ ^ 2 * (4 * 1 + 3 * (1 * ε + ε * 1))) ε :=
    HasDerivAt.const_add (-P₀) (HasDerivAt.const_mul (P₂ * X₀ ^ 2)
      (HasDerivAt.add (HasDerivAt.const_mul 4 hid) (HasDerivAt.const_mul 3 hsq)))
  rw [hp, hρ, dp.deriv, dρ.deriv]
  have h : 2 * P₂ * X₀ ^ 2 ≠ 0 := mul_ne_zero (mul_ne_zero two_ne_zero hP₂) (pow_ne_zero 2 hX₀)
  rw [show P₂ * X₀ ^ 2 * (1 * ε + ε * 1) = 2 * P₂ * X₀ ^ 2 * ε by ring,
    show P₂ * X₀ ^ 2 * (4 * 1 + 3 * (1 * ε + ε * 1)) = 2 * P₂ * X₀ ^ 2 * (2 + 3 * ε) by ring,
    mul_div_mul_left _ _ h]

/-- **Conservation of the elements** (script docstring, line "conservation of the elements"):
for `X = X₀ (1 + ε)` the law `P'(X) √X a³ = K` is the same as `ε √(1 + ε) = ε₁ / a³` with
`ε₁ = K / (2 P₂ X₀ √X₀)`.  Exact.  Hypotheses: `P₂ ≠ 0`, `X₀ > 0`, `a ≠ 0`.  The physical domain is
`X ≥ 0`, that is `ε ≥ -1`; it is not a hypothesis because for `ε < -1` Lean's `√` of a negative
number is `0` and both sides then say `K = 0`.  Note that `ε₁` is the value of `ε √(1 + ε)` at
`a = 1`, not of `ε`. -/
theorem conservation_law (P₀ P₂ X₀ ε a K : ℝ) (hP₂ : P₂ ≠ 0) (hX₀ : 0 < X₀) (ha : a ≠ 0) :
    deriv (pressure P₀ P₂ X₀) (X₀ * (1 + ε)) * √(X₀ * (1 + ε)) * a ^ 3 = K
      ↔ ε * √(1 + ε) = K / (2 * P₂ * X₀ * √X₀) / a ^ 3 := by
  have hs : √X₀ ≠ 0 := (Real.sqrt_pos.mpr hX₀).ne'
  have hC : 2 * P₂ * X₀ * √X₀ ≠ 0 :=
    mul_ne_zero (mul_ne_zero (mul_ne_zero two_ne_zero hP₂) hX₀.ne') hs
  rw [deriv_pressure, Real.sqrt_mul hX₀.le, eq_div_iff (pow_ne_zero 3 ha), eq_div_iff hC]
  constructor <;> intro h <;> linarith

/-! ## Leading order, with its error -/

/-- The elementary inequality behind "matter-like to first order": for `ε ≥ 0`,
`4 ε √(1+ε) ≤ 4 ε + 3 ε² ≤ (1 + ε/4) · 4 ε √(1+ε)`, and `ε ≤ ε √(1+ε)`. -/
theorem charge_vs_energy (ε : ℝ) (hε : 0 ≤ ε) :
    4 * (ε * √(1 + ε)) ≤ 4 * ε + 3 * ε ^ 2 ∧
      4 * ε + 3 * ε ^ 2 ≤ (1 + ε / 4) * (4 * (ε * √(1 + ε))) ∧
      ε ≤ ε * √(1 + ε) := by
  have hs2 : √(1 + ε) ^ 2 = 1 + ε := Real.sq_sqrt (by linarith)
  have hs1 : 1 ≤ √(1 + ε) := Real.one_le_sqrt.mpr (by linarith)
  set s := √(1 + ε) with hs
  have hεs : ε = s ^ 2 - 1 := by linarith
  have h0 : 0 ≤ s - 1 := by linarith
  refine ⟨?_, ?_, ?_⟩
  · have : 0 ≤ ε * ((3 * s - 1) * (s - 1)) := mul_nonneg hε (mul_nonneg (by linarith) h0)
    nlinarith
  · have : 0 ≤ ε * (s - 1) ^ 3 := mul_nonneg hε (pow_nonneg h0 3)
    nlinarith
  · nlinarith

/-- **The excitation is pressureless matter to leading order** (README row P5,
"ρ_Λ + ρ_m a⁻³"; script check (1), "with relative error O(eps)").  If the conservation law
`ε √(1+ε) = ε₁/a³` holds with `ε ≥ 0`, then the excitation energy `ρ - ρ_Λ = P₂ X₀² (4ε + 3ε²)`
lies between `ρ_m a⁻³` and `(1 + ε/4) ρ_m a⁻³`, where `ρ_m = 4 P₂ X₀² ε₁`; and `ε ≤ ε₁/a³`.
So the `a⁻³` law is exact only in the limit `ε → 0`; its relative error is at most
`ε/4 ≤ ε₁/(4 a³)`.  Hypotheses: `P₂ ≥ 0` (positive excitation energy) and `ε ≥ 0`. -/
theorem excitation_scales_as_matter (P₂ X₀ ε ε₁ a : ℝ) (hP₂ : 0 ≤ P₂) (hε : 0 ≤ ε)
    (hcons : ε * √(1 + ε) = ε₁ / a ^ 3) :
    4 * P₂ * X₀ ^ 2 * ε₁ / a ^ 3 ≤ P₂ * X₀ ^ 2 * (4 * ε + 3 * ε ^ 2) ∧
      P₂ * X₀ ^ 2 * (4 * ε + 3 * ε ^ 2) ≤ (1 + ε / 4) * (4 * P₂ * X₀ ^ 2 * ε₁ / a ^ 3) ∧
      ε ≤ ε₁ / a ^ 3 := by
  obtain ⟨h1, h2, h3⟩ := charge_vs_energy ε hε
  have hS : 0 ≤ P₂ * X₀ ^ 2 := mul_nonneg hP₂ (sq_nonneg X₀)
  have e : 4 * P₂ * X₀ ^ 2 * ε₁ / a ^ 3 = P₂ * X₀ ^ 2 * (4 * (ε₁ / a ^ 3)) := by ring
  rw [e, ← hcons]
  refine ⟨mul_le_mul_of_nonneg_left h1 hS, ?_, h3⟩
  calc P₂ * X₀ ^ 2 * (4 * ε + 3 * ε ^ 2)
      ≤ P₂ * X₀ ^ 2 * ((1 + ε / 4) * (4 * (ε * √(1 + ε)))) := mul_le_mul_of_nonneg_left h2 hS
    _ = (1 + ε / 4) * (P₂ * X₀ ^ 2 * (4 * (ε * √(1 + ε)))) := by ring

/-- **The expansion rate is that of flat ΛCDM up to `ε/4`** (README row P5, "The expansion
history is that of flat ΛCDM"; `modules/cosmology.py`, `E(z)² = Ω_m (1+z)³ + 1 - Ω_m`; script
check (2)).  Normalize the excitation energy today (`a = 1`, `ε = ε₀`) to `Ω_m`, in units where
`S = P₂ X₀²/ρ_crit`.  Then at scale factor `a` the fluid's matter-like term `S (4ε + 3ε²)` and
the ΛCDM term `Ω_m a⁻³` agree up to the factors `1 + ε₀/4` and `1 + ε/4`.  The module's formula is
therefore the `ε → 0` limit of the model, not an exact consequence of P5. -/
theorem matter_term_vs_lcdm (S ε₀ ε a Ωm : ℝ) (hS : 0 ≤ S) (hε₀ : 0 ≤ ε₀) (hε : 0 ≤ ε)
    (ha : 0 < a) (hcons : ε * √(1 + ε) = ε₀ * √(1 + ε₀) / a ^ 3)
    (hnorm : Ωm = S * (4 * ε₀ + 3 * ε₀ ^ 2)) :
    Ωm / a ^ 3 ≤ (1 + ε₀ / 4) * (S * (4 * ε + 3 * ε ^ 2)) ∧
      S * (4 * ε + 3 * ε ^ 2) ≤ (1 + ε / 4) * (Ωm / a ^ 3) := by
  obtain ⟨h1, h2, -⟩ := charge_vs_energy ε hε
  obtain ⟨k1, k2, -⟩ := charge_vs_energy ε₀ hε₀
  have ha3 : 0 < a ^ 3 := pow_pos ha 3
  have hq : ε₀ * √(1 + ε₀) = ε * √(1 + ε) * a ^ 3 := by
    rw [hcons]
    field_simp
  have hq0 : 0 ≤ ε * √(1 + ε) := mul_nonneg hε (Real.sqrt_nonneg _)
  rw [hnorm]
  constructor
  · rw [div_le_iff₀ ha3]
    calc S * (4 * ε₀ + 3 * ε₀ ^ 2)
        ≤ S * ((1 + ε₀ / 4) * (4 * (ε₀ * √(1 + ε₀)))) := mul_le_mul_of_nonneg_left k2 hS
      _ = (1 + ε₀ / 4) * (S * (4 * (ε * √(1 + ε)))) * a ^ 3 := by rw [hq]; ring
      _ ≤ (1 + ε₀ / 4) * (S * (4 * ε + 3 * ε ^ 2)) * a ^ 3 := by
          apply mul_le_mul_of_nonneg_right _ ha3.le
          exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left h1 hS) (by linarith)
  · calc S * (4 * ε + 3 * ε ^ 2)
        ≤ S * ((1 + ε / 4) * (4 * (ε * √(1 + ε)))) := mul_le_mul_of_nonneg_left h2 hS
      _ = (1 + ε / 4) * (S * (4 * (ε₀ * √(1 + ε₀))) / a ^ 3) := by
          rw [hq]
          field_simp
      _ ≤ (1 + ε / 4) * (S * (4 * ε₀ + 3 * ε₀ ^ 2) / a ^ 3) := by
          apply mul_le_mul_of_nonneg_left _ (by linarith)
          exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left k1 hS) ha3.le

/-- **Equation of state of the excitation** (script check (1), "pressureless matter"): the ratio
of excitation pressure `P₂ X₀² ε²` to excitation energy `P₂ X₀² (4ε + 3ε²)` is `w = ε/(4 + 3ε)`.
For `ε > 0` it is positive, below `ε/4` (pressureless as `ε → 0`) and below `1/3`. -/
theorem excitation_equation_of_state (P₂ X₀ ε : ℝ) (hP₂ : P₂ ≠ 0) (hX₀ : X₀ ≠ 0) (hε : 0 < ε) :
    P₂ * X₀ ^ 2 * ε ^ 2 / (P₂ * X₀ ^ 2 * (4 * ε + 3 * ε ^ 2)) = ε / (4 + 3 * ε) ∧
      0 < ε / (4 + 3 * ε) ∧ ε / (4 + 3 * ε) < ε / 4 ∧ ε / (4 + 3 * ε) < 1 / 3 := by
  have h4 : 0 < 4 + 3 * ε := by linarith
  refine ⟨?_, by positivity, ?_, ?_⟩
  · have h : P₂ * X₀ ^ 2 * ε ≠ 0 := mul_ne_zero (mul_ne_zero hP₂ (pow_ne_zero 2 hX₀)) hε.ne'
    rw [show P₂ * X₀ ^ 2 * ε ^ 2 = P₂ * X₀ ^ 2 * ε * ε by ring,
      show P₂ * X₀ ^ 2 * (4 * ε + 3 * ε ^ 2) = P₂ * X₀ ^ 2 * ε * (4 + 3 * ε) by ring,
      mul_div_mul_left _ _ h]
  · exact div_lt_div_of_pos_left hε (by norm_num) (by linarith)
  · rw [div_lt_div_iff₀ h4 (by norm_num)]
    linarith

/-- **Far from equilibrium the excitation is radiation-like** (script check (3)): as `ε → ∞`
both `w = ε/(4 + 3ε)` and `c_s² = ε/(2 + 3ε)` tend to `1/3`.  With `ε ≤ ε₁/a³` from
`excitation_scales_as_matter` this is why the fluid is matter-like back to redshift `z` only if
`ε₁ (1+z)³` is small. -/
theorem far_from_equilibrium_is_radiation :
    Tendsto (fun ε : ℝ => ε / (4 + 3 * ε)) atTop (𝓝 (1 / 3)) ∧
      Tendsto (fun ε : ℝ => ε / (2 + 3 * ε)) atTop (𝓝 (1 / 3)) := by
  have key : ∀ k : ℝ, Tendsto (fun ε : ℝ => ε / (k + 3 * ε)) atTop (𝓝 (1 / 3)) := by
    intro k
    have h1 : Tendsto (fun ε : ℝ => k / ε) atTop (𝓝 0) := tendsto_const_nhds.div_atTop tendsto_id
    have h2 : Tendsto (fun ε : ℝ => 1 / (k / ε + 3)) atTop (𝓝 (1 / (0 + 3))) :=
      Tendsto.div tendsto_const_nhds (h1.add tendsto_const_nhds) (by norm_num)
    have h3 : (fun ε : ℝ => 1 / (k / ε + 3)) =ᶠ[atTop] fun ε : ℝ => ε / (k + 3 * ε) := by
      filter_upwards [eventually_gt_atTop (0 : ℝ), eventually_gt_atTop (-k / 3)] with ε hε hk
      have : k + 3 * ε ≠ 0 := by
        have : 0 < k + 3 * ε := by
          have := (div_lt_iff₀ (by norm_num : (0 : ℝ) < 3)).mp hk
          linarith
        exact this.ne'
      have : k / ε + 3 ≠ 0 := by
        have e : k / ε + 3 = (k + 3 * ε) / ε := by field_simp
        rw [e]
        exact div_ne_zero this hε.ne'
      field_simp
    have h4 := h2.congr' h3
    simpa using h4
  exact ⟨key 4, key 2⟩

/-- The charge `ε √(1+ε)` is strictly increasing for `ε ≥ 0`, so the conservation law determines
`ε` from `a` uniquely (the script's `eps_of_a` is well defined). -/
theorem charge_strictMonoOn : StrictMonoOn (fun ε : ℝ => ε * √(1 + ε)) (Set.Ici 0) := by
  intro x hx y hy hxy
  have hx0 : (0 : ℝ) ≤ x := hx
  have hsx : 0 < √(1 + x) := Real.sqrt_pos.mpr (by linarith)
  have hs : √(1 + x) ≤ √(1 + y) := Real.sqrt_le_sqrt (by linarith)
  calc x * √(1 + x) < y * √(1 + x) := mul_lt_mul_of_pos_right hxy hsx
    _ ≤ y * √(1 + y) := mul_le_mul_of_nonneg_left hs (by linarith)

end Fluid4D.OneFluid
