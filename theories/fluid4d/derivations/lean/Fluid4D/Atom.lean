module

public import Mathlib

/-!
# One-electron atoms (fluid4d, `modules/atomic.py`)

Postulate P8 and `modules/atomic.py` answer with `E_n = -μ c² (Z α)²/(2 n²)`, the energies of the
stationary states of a fluid with capillarity `ħ²/(4 m² ρ)` around a Coulomb centre, and the
module's docstring adds that `n` is not the circulation and that "the ground state does not flow:
it is held up by the capillary pressure alone".  Two things are checked here, and they are
different things:

1. **Two static states of the Madelung fluid itself**: with zero velocity the stationary
   equations reduce to "quantum potential + Coulomb potential = constant",
   `-(ħ²/2m) ∇²√ρ/√ρ - k/r = E`.  The profiles `√ρ = e^{-r/a}` and `√ρ = (1 - r/2a) e^{-r/2a}`,
   `a = ħ²/(m k)`, satisfy it with `E = E₁` and `E = E₁/4`.  Both have zero circulation.

2. **The circular-orbit shortcut** (Bohr 1913): force balance on a circular streamline plus
   circulation `n h/m` gives the same `E_n` for every `n`.  This is *not* a state of the Madelung
   fluid: in its stationary states the circulation about the axis is `m_ℓ h/m` with
   `|m_ℓ| ≤ n - 1`.  The shortcut reproduces the energies of the Coulomb problem; it is not a
   derivation of them from P8.  It is kept because an earlier docstring of the module gave it as
   the reason, and so that the difference is on record.

**Not formalized**: the levels `n ≥ 3` and the states with flow, the statement that there are no
other bound-state energies, the reduction of the two-body problem to the reduced mass `μ`, and
the equivalence of the Madelung equations (with quantized circulation) to Schrödinger's.
-/

@[expose] public section

namespace Fluid4D.Atom

open Real

/-! ## The circular-orbit shortcut -/

/-- **Circular streamline with circulation `n h/m`** (Bohr's shortcut to the `E_n` of
`modules/atomic.py`; not the reason the module gives).  On a circle of radius `r` around a centre that
attracts with force `k/r²`, force balance `m v²/r = k/r²` and circulation
`∮ v·dl = 2π r v = n h/m` (written with `h = 2π ħ`) force `v = k/(n ħ)`, `r = n² ħ²/(m k)` and
`E = m v²/2 - k/r = -m k²/(2 n² ħ²)`.  Hypotheses: `m, r, ħ > 0` and `n ≠ 0`.
This is Bohr's shortcut, not a solution of the Madelung equations; see the file header. -/
theorem circular_orbit_levels (m k ħ v r : ℝ) (n : ℕ) (hm : 0 < m) (hr : 0 < r) (hħ : 0 < ħ)
    (hn : n ≠ 0) (hforce : m * v ^ 2 / r = k / r ^ 2)
    (hcirc : 2 * π * r * v = n * (2 * π * ħ) / m) :
    v = k / (n * ħ) ∧ r = n ^ 2 * ħ ^ 2 / (m * k) ∧
      m * v ^ 2 / 2 - k / r = -(m * k ^ 2 / (2 * n ^ 2 * ħ ^ 2)) := by
  have hn' : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hn
  have h2π : 2 * π ≠ 0 := mul_ne_zero two_ne_zero pi_ne_zero
  have hnħ : (n : ℝ) * ħ ≠ 0 := mul_ne_zero hn' hħ.ne'
  -- angular momentum m r v = n ħ
  have h1 : m * r * v = n * ħ := by
    rw [eq_div_iff hm.ne'] at hcirc
    exact mul_left_cancel₀ h2π (by linarith)
  -- m v² r = k
  have h2 : m * v ^ 2 * r = k := by
    rw [div_eq_div_iff hr.ne' (pow_ne_zero 2 hr.ne')] at hforce
    exact mul_right_cancel₀ hr.ne' (by linarith)
  have hk : k = n * ħ * v := by
    calc k = m * r * v * v := by rw [← h2]; ring
      _ = n * ħ * v := by rw [h1]
  have hv0 : v ≠ 0 := by
    rintro rfl
    apply hnħ
    rw [← h1]
    ring
  have hk0 : k ≠ 0 := by
    rw [hk]
    exact mul_ne_zero hnħ hv0
  have hv : v = k / (n * ħ) := by
    rw [eq_div_iff hnħ, hk]
    ring
  have hr' : r = n ^ 2 * ħ ^ 2 / (m * k) := by
    rw [eq_div_iff (mul_ne_zero hm.ne' hk0), hk]
    calc r * (m * (n * ħ * v)) = m * r * v * (n * ħ) := by ring
      _ = n ^ 2 * ħ ^ 2 := by rw [h1]; ring
  have hkr : k / r = m * v ^ 2 := by
    rw [div_eq_iff hr.ne']
    linarith
  refine ⟨hv, hr', ?_⟩
  rw [hkr, hv]
  field_simp
  ring

/-- **Hydrogen-like levels** (`binding_energy_joule` in `modules/atomic.py`): with the Coulomb
strength `k = Z α ħ c` the circular-orbit energy is `-m c² (Z α)²/(2 n²)` and the speed is
`Z α c/n`.  The module uses the reduced mass for `m`; that reduction is not formalized. -/
theorem hydrogenic_levels (m c α Z ħ v r : ℝ) (n : ℕ) (hm : 0 < m) (hr : 0 < r) (hħ : 0 < ħ)
    (hn : n ≠ 0) (hforce : m * v ^ 2 / r = Z * α * ħ * c / r ^ 2)
    (hcirc : 2 * π * r * v = n * (2 * π * ħ) / m) :
    v = Z * α * c / n ∧
      m * v ^ 2 / 2 - Z * α * ħ * c / r = -(m * c ^ 2 * (Z * α) ^ 2 / (2 * n ^ 2)) := by
  obtain ⟨hv, -, hE⟩ := circular_orbit_levels m (Z * α * ħ * c) ħ v r n hm hr hħ hn hforce hcirc
  have hn' : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hn
  constructor
  · rw [hv]
    field_simp
  · rw [hE]
    field_simp

/-! ## Static states of the Madelung fluid -/

/-- The Laplacian of a spherically symmetric function `R(r)`: `R'' + (2/r) R'`. -/
noncomputable def radialLaplacian (R : ℝ → ℝ) (r : ℝ) : ℝ := deriv (deriv R) r + 2 / r * deriv R r

/-- Derivative of `(A + B s) e^{-κ s}`. -/
theorem hasDerivAt_linear_mul_exp (A B κ s : ℝ) :
    HasDerivAt (fun s : ℝ => (A + B * s) * exp (-κ * s))
      (((B - κ * A) + (-κ * B) * s) * exp (-κ * s)) s := by
  have h1 : HasDerivAt (fun s : ℝ => -κ * s) (-κ * 1) s :=
    HasDerivAt.const_mul (-κ) (hasDerivAt_id s)
  have h2 : HasDerivAt (fun s : ℝ => exp (-κ * s)) (exp (-κ * s) * (-κ * 1)) s := HasDerivAt.exp h1
  have h3 : HasDerivAt (fun s : ℝ => A + B * s) (B * 1) s :=
    HasDerivAt.const_add A (HasDerivAt.const_mul B (hasDerivAt_id s))
  exact (HasDerivAt.mul h3 h2).congr_deriv (by ring)

/-- The radial Laplacian of `(A + B s) e^{-κ s}` in closed form. -/
theorem radialLaplacian_linear_mul_exp (A B κ r : ℝ) :
    radialLaplacian (fun s : ℝ => (A + B * s) * exp (-κ * s)) r
      = ((κ ^ 2 * A - 2 * κ * B + κ ^ 2 * B * r) + 2 / r * ((B - κ * A) - κ * B * r))
          * exp (-κ * r) := by
  have d1 : deriv (fun s : ℝ => (A + B * s) * exp (-κ * s))
      = fun s : ℝ => ((B - κ * A) + (-κ * B) * s) * exp (-κ * s) :=
    funext fun s => (hasDerivAt_linear_mul_exp A B κ s).deriv
  unfold radialLaplacian
  rw [d1, (hasDerivAt_linear_mul_exp (B - κ * A) (-κ * B) κ r).deriv]
  ring

/-- **The ground state of the Madelung fluid is static, and its size and energy are forced**
(docstring of `modules/atomic.py`: "the ground state does not flow: it is held up by the capillary
pressure alone").
For a fluid at rest with density `ρ = R²`, `R(r) = e^{-κ r}`, the stationary Madelung (Bernoulli)
equation with zero velocity, `-(ħ²/2m) ∇²R/R - k/r = E`, holds at every `r > 0` if and only if
`κ = m k/ħ²` (the inverse Bohr radius) and `E = -m k²/(2 ħ²)`, the `n = 1` value of
`modules/atomic.py`.  The flow has zero circulation. -/
theorem madelung_static_exponential_iff (m k ħ κ E : ℝ) (hm : 0 < m) (hħ : 0 < ħ) :
    (∀ r : ℝ, 0 < r →
        -(ħ ^ 2 / (2 * m)) * radialLaplacian (fun s : ℝ => exp (-κ * s)) r / exp (-κ * r) - k / r = E)
      ↔ κ = m * k / ħ ^ 2 ∧ E = -(m * k ^ 2 / (2 * ħ ^ 2)) := by
  have e : (fun s : ℝ => exp (-κ * s)) = fun s : ℝ => (1 + 0 * s) * exp (-κ * s) := by
    funext s
    ring
  have key : ∀ r : ℝ, 0 < r →
      -(ħ ^ 2 / (2 * m)) * radialLaplacian (fun s : ℝ => exp (-κ * s)) r / exp (-κ * r) - k / r
        = -(ħ ^ 2 / (2 * m)) * (κ ^ 2 - 2 * κ / r) - k / r := by
    intro r hr
    rw [e, radialLaplacian_linear_mul_exp]
    have he : exp (-κ * r) ≠ 0 := (exp_pos _).ne'
    field_simp
    ring
  constructor
  · intro h
    have h1 := h 1 one_pos
    have h2 := h 2 two_pos
    rw [key 1 one_pos] at h1
    rw [key 2 two_pos] at h2
    have hκ : κ = m * k / ħ ^ 2 := by
      have : ħ ^ 2 * κ = m * k := by
        field_simp at h1 h2
        linarith
      rw [eq_div_iff (pow_ne_zero 2 hħ.ne')]
      linarith
    refine ⟨hκ, ?_⟩
    rw [← h1, hκ]
    field_simp
    ring
  · rintro ⟨hκ, hE⟩ r hr
    rw [key r hr, hκ, hE]
    field_simp
    ring

/-- **A second static state, with a quarter of the binding energy** (the `n = 2` value of
`modules/atomic.py`).  The profile `R(r) = (1 - κ r) e^{-κ r}` with `κ = m k/(2 ħ²)` satisfies
`-(ħ²/2m) ∇²R - (k/r) R = E R` with `E = -m k²/(2·2² ħ²)` at every `r > 0`.  The equation is
written multiplied by `R` because `R` vanishes on the sphere `κ r = 1`, where the density is zero.
This state also has zero circulation: the principal number `n` of the energy is not a
circulation number. -/
theorem madelung_static_2s (m k ħ r : ℝ) (hm : 0 < m) (hħ : 0 < ħ) (hr : 0 < r) :
    -(ħ ^ 2 / (2 * m))
          * radialLaplacian (fun s : ℝ => (1 - m * k / (2 * ħ ^ 2) * s) * exp (-(m * k / (2 * ħ ^ 2)) * s)) r
        - k / r * ((1 - m * k / (2 * ħ ^ 2) * r) * exp (-(m * k / (2 * ħ ^ 2)) * r))
      = -(m * k ^ 2 / (2 * 2 ^ 2 * ħ ^ 2))
          * ((1 - m * k / (2 * ħ ^ 2) * r) * exp (-(m * k / (2 * ħ ^ 2)) * r)) := by
  have e : (fun s : ℝ => (1 - m * k / (2 * ħ ^ 2) * s) * exp (-(m * k / (2 * ħ ^ 2)) * s))
      = fun s : ℝ => (1 + -(m * k / (2 * ħ ^ 2)) * s) * exp (-(m * k / (2 * ħ ^ 2)) * s) := by
    funext s
    ring
  rw [e, radialLaplacian_linear_mul_exp]
  field_simp
  ring

end Fluid4D.Atom
