module

public import Mathlib

/-!
# The ground state has no rest frame (fluid4d postulate P2), and the stiffness of the medium

README, "What follows", row P2: "The ground state has stress `-(Λ/κ) g`: isotropic in four
dimensions.  A medium whose stress is proportional to its metric has no rest frame."  Row P1–P3
quotes the curvature stiffness `1/κ = c⁴/8πG` as "4.8 × 10⁴² N".

Checked here, in special relativity with `c = 1` and signature `(-,+,+,+)`:

* a stress-energy tensor proportional to the Minkowski metric is unchanged by every Lorentz
  transformation;
* among perfect fluids `diag(ρ, p, p, p)` the converse holds: a boost leaves the tensor unchanged
  only if `p = -ρ`.  For any other equation of state the boosted observer sees a momentum density
  `γ² β (ρ + p)`, which tells him that he moves;
* the number `4.8 × 10⁴²`;
* the sign and size of the pull that the equilibrium tension adds to the field of a point mass.

**Not formalized**: that the ground state of the medium of P1–P3 has this stress (that is the
`Λ` term of the Einstein equations, and rests on Lovelock's theorem, which is cited and not
checked), and that "motion through the medium is undetectable" for *excitations* of the medium,
which is the content of P4 and is a postulate.
-/

@[expose] public section

namespace Fluid4D.Vacuum

open Matrix

/-- The Minkowski metric `η = diag(-1, 1, 1, 1)`. -/
def minkowski : Matrix (Fin 4) (Fin 4) ℝ :=
  !![-1, 0, 0, 0; 0, 1, 0, 0; 0, 0, 1, 0; 0, 0, 0, 1]

/-- A boost along the first axis with velocity `β` and Lorentz factor `γ`. -/
def boost (β γ : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![γ, γ * β, 0, 0; γ * β, γ, 0, 0; 0, 0, 1, 0; 0, 0, 0, 1]

/-- The stress-energy tensor `T^{μν}` of a perfect fluid in its rest frame: energy density `ρ`,
pressure `p`. -/
def perfectFluid (ρ p : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![ρ, 0, 0, 0; 0, p, 0, 0; 0, 0, p, 0; 0, 0, 0, p]

/-- `boost β γ` is a Lorentz transformation when `γ² (1 - β²) = 1`: it preserves the Minkowski
metric.  (A check that the matrix above is the boost and not something else.) -/
theorem boost_preserves_minkowski (β γ : ℝ) (hγ : γ ^ 2 * (1 - β ^ 2) = 1) :
    boost β γ * minkowski * (boost β γ)ᵀ = minkowski := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [boost, minkowski, Matrix.mul_apply, Fin.sum_univ_four] <;> nlinarith

/-- **A stress proportional to the metric looks the same in every frame** (README row P2).  If
`L` preserves the Minkowski metric then it preserves every multiple of it. -/
theorem metric_stress_invariant (L : Matrix (Fin 4) (Fin 4) ℝ) (s : ℝ)
    (hL : L * minkowski * Lᵀ = minkowski) : L * (s • minkowski) * Lᵀ = s • minkowski := by
  rw [Matrix.mul_smul, Matrix.smul_mul, hL]

/-- The vacuum equation of state is a multiple of the metric: `diag(ρ, -ρ, -ρ, -ρ) = -ρ η`. -/
theorem perfectFluid_vacuum (ρ : ℝ) : perfectFluid ρ (-ρ) = (-ρ) • minkowski := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [perfectFluid, minkowski]

/-- A perfect fluid seen by an observer moving at `-β`: energy density `γ² (ρ + β² p)`, momentum
density `γ² β (ρ + p)`, longitudinal stress `γ² (p + β² ρ)`. -/
theorem boosted_perfectFluid (ρ p β γ : ℝ) :
    boost β γ * perfectFluid ρ p * (boost β γ)ᵀ =
      !![γ ^ 2 * (ρ + β ^ 2 * p), γ ^ 2 * β * (ρ + p), 0, 0;
         γ ^ 2 * β * (ρ + p), γ ^ 2 * (p + β ^ 2 * ρ), 0, 0;
         0, 0, p, 0;
         0, 0, 0, p] := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [boost, perfectFluid, Matrix.mul_apply, Fin.sum_univ_four] <;> ring

/-- **Only the vacuum equation of state has no rest frame** (README row P2; with
`OneFluid.ground_state_is_lambda` this is the ground state of P5 as well).  For a boost with
`β ≠ 0`, the stress-energy tensor of a perfect fluid is unchanged if and only if `ρ + p = 0`. -/
theorem no_rest_frame_iff (ρ p β γ : ℝ) (hβ : β ≠ 0) (hγ : γ ^ 2 * (1 - β ^ 2) = 1) :
    boost β γ * perfectFluid ρ p * (boost β γ)ᵀ = perfectFluid ρ p ↔ ρ + p = 0 := by
  have hγ0 : γ ≠ 0 := by
    rintro rfl
    simp at hγ
  constructor
  · intro h
    rw [boosted_perfectFluid] at h
    have h01 := congrFun (congrFun h 0) 1
    have h01' : γ ^ 2 * β * (ρ + p) = 0 := by simpa [perfectFluid] using h01
    have hne : γ ^ 2 * β ≠ 0 := mul_ne_zero (pow_ne_zero 2 hγ0) hβ
    exact (mul_eq_zero.mp h01').resolve_left hne
  · intro h
    have hp : p = -ρ := by linarith
    rw [hp, perfectFluid_vacuum]
    exact metric_stress_invariant _ _ (boost_preserves_minkowski β γ hγ)

/-- **The curvature stiffness of the medium** (README row P1–P3: "a curvature stiffness
`1/κ = c⁴/8πG` (a force, 4.8 × 10⁴² N)").  With the defined `c = 299 792 458 m/s` and the
CODATA 2018 value `G = 6.6743 × 10⁻¹¹ m³ kg⁻¹ s⁻²`, `c⁴/(8πG)` lies between `4.80 × 10⁴²` and
`4.82 × 10⁴²` newtons. -/
theorem curvature_stiffness_value :
    (4.80e42 : ℝ) < (299792458 : ℝ) ^ 4 / (8 * Real.pi * 6.6743e-11) ∧
      (299792458 : ℝ) ^ 4 / (8 * Real.pi * 6.6743e-11) < 4.82e42 := by
  have h1 := Real.pi_gt_d2
  have h2 := Real.pi_lt_d2
  have hpos : (0 : ℝ) < 8 * Real.pi * 6.6743e-11 := by positivity
  constructor
  · rw [lt_div_iff₀ hpos]
    norm_num at h2 ⊢
    linarith
  · rw [div_lt_iff₀ hpos]
    norm_num at h1 ⊢
    linarith

/-- **The equilibrium tension pushes** (`anomalous_acceleration` in `modules/dynamics.py`: "The
equilibrium tension of the medium pushes (Schwarzschild–de Sitter)").  The Newtonian potential
read off the Schwarzschild–de Sitter metric, `Φ = -GM/r - Λ c² r²/6`, gives the radial
acceleration `-dΦ/dr = -GM/r² + (Λ c²/3) r`; with `Λ = 3 (1 - Ω_m) H₀²/c²` the second term is
`(1 - Ω_m) H₀² r`, outward for `Ω_m < 1`.  That `-c² g_tt/2` of that metric is this potential, and
that the metric solves Einstein's equations with `Λ`, are not formalized. -/
theorem tension_pushes (μ Λ c H₀ Ωm r : ℝ) (hc : c ≠ 0) (hr : r ≠ 0)
    (hΛ : Λ = 3 * (1 - Ωm) * H₀ ^ 2 / c ^ 2) :
    HasDerivAt (fun s : ℝ => -(μ / s) - Λ * c ^ 2 * s ^ 2 / 6) (μ / r ^ 2 - Λ * c ^ 2 / 3 * r) r ∧
      -(μ / r ^ 2 - Λ * c ^ 2 / 3 * r) = -(μ / r ^ 2) + (1 - Ωm) * H₀ ^ 2 * r := by
  constructor
  · have hinv : HasDerivAt (fun s : ℝ => s⁻¹) (-(r ^ 2)⁻¹) r := hasDerivAt_inv hr
    have hsq : HasDerivAt (fun s : ℝ => s * s) (1 * r + r * 1) r :=
      HasDerivAt.mul (hasDerivAt_id r) (hasDerivAt_id r)
    have h := HasDerivAt.sub (HasDerivAt.neg (HasDerivAt.const_mul μ hinv))
      (HasDerivAt.const_mul (Λ * c ^ 2 / 6) hsq)
    have e : (fun s : ℝ => -(μ / s) - Λ * c ^ 2 * s ^ 2 / 6)
        = fun s : ℝ => -(μ * s⁻¹) - Λ * c ^ 2 / 6 * (s * s) := by
      funext s
      ring
    rw [e]
    refine h.congr_deriv ?_
    field_simp
    ring
  · rw [hΛ]
    field_simp
    ring

end Fluid4D.Vacuum
