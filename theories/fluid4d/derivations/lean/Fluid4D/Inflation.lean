module

public import Mathlib

/-!
# The next gradient order: tilt and tensor ratio (fluid4d postulate P7)

P7 adds `ℓ² R²` to the action of P3.  README row P7 quotes
`n_s = 1 - 2/N` and `r = 12/N²` as the leading order, and `modules/cosmology.py` uses the full
slow-roll expressions listed in its docstring.

**Taken as input, not formalized** (Starobinsky 1980; Whitt 1984; Mukhanov & Chibisov 1981):

* that `R + ℓ² R²` gravity is Einstein gravity plus one scalar `φ` with potential
  `V(φ) = V₀ (1 - e^{-√(2/3) φ})²` in units of the reduced Planck mass;
* the slow-roll formulas `ε = ½ (V'/V)²`, `η = V''/V`, `n_s = 1 - 6ε + 2η`, `r = 16ε`, and
  `dN/dφ = V/V'` for the number of e-folds.

**Proved here**: the slow-roll parameters of that potential, exactly; the e-fold integral; the
field value at which inflation ends; and the sense in which `1 - 2/N` and `12/N²` follow: they are the *leading terms* for
large `N` when `N` stands for `(3/4) e^{√(2/3) φ}`, with the exact correction factors
`(1 + 3/4N)/(1 - 3/4N)²` and `1/(1 - 3/4N)²`, both above `1`.  The e-fold count proper differs from
`(3/4) e^{√(2/3) φ}` by a logarithm and a constant (`efolds_integral`, `end_of_inflation`); that is the
form `modules/cosmology.py` uses, solved numerically for `x` (the numerical solution is not checked
here, only that the root is unique: `efolds_strictMonoOn`).
-/

@[expose] public section

namespace Fluid4D.Inflation

open Real Filter Topology

/-- The Einstein-frame potential of `R + ℓ² R²` gravity, reduced Planck mass `= 1`:
`V(φ) = V₀ (1 - e^{-√(2/3) φ})²`. -/
noncomputable def potential (V₀ φ : ℝ) : ℝ := V₀ * (1 - exp (-√(2 / 3) * φ)) ^ 2

/-- `V'(φ) = 2 V₀ √(2/3) e^{-√(2/3) φ} (1 - e^{-√(2/3) φ})`. -/
theorem potential_hasDerivAt (V₀ φ : ℝ) :
    HasDerivAt (potential V₀)
      (2 * V₀ * √(2 / 3) * exp (-√(2 / 3) * φ) * (1 - exp (-√(2 / 3) * φ))) φ := by
  have h1 : HasDerivAt (fun s : ℝ => -√(2 / 3) * s) (-√(2 / 3) * 1) φ :=
    HasDerivAt.const_mul (-√(2 / 3)) (hasDerivAt_id φ)
  have h2 : HasDerivAt (fun s : ℝ => 1 - exp (-√(2 / 3) * s))
      (-(exp (-√(2 / 3) * φ) * (-√(2 / 3) * 1))) φ :=
    HasDerivAt.const_sub 1 (HasDerivAt.exp h1)
  have h3 := HasDerivAt.const_mul V₀ (HasDerivAt.mul h2 h2)
  have e : potential V₀
      = fun s : ℝ => V₀ * ((1 - exp (-√(2 / 3) * s)) * (1 - exp (-√(2 / 3) * s))) := by
    funext s
    unfold potential
    ring
  rw [e]
  exact h3.congr_deriv (by ring)

/-- `V''(φ) = (4/3) V₀ e^{-√(2/3) φ} (2 e^{-√(2/3) φ} - 1)`. -/
theorem deriv_potential_hasDerivAt (V₀ φ : ℝ) :
    HasDerivAt (deriv (potential V₀))
      (4 / 3 * V₀ * exp (-√(2 / 3) * φ) * (2 * exp (-√(2 / 3) * φ) - 1)) φ := by
  have e : deriv (potential V₀)
      = fun s : ℝ => 2 * V₀ * √(2 / 3) * (exp (-√(2 / 3) * s) * (1 - exp (-√(2 / 3) * s))) := by
    funext s
    rw [(potential_hasDerivAt V₀ s).deriv]
    ring
  have ha : √(2 / 3) ^ 2 = 2 / 3 := Real.sq_sqrt (by norm_num)
  have h1 : HasDerivAt (fun s : ℝ => -√(2 / 3) * s) (-√(2 / 3) * 1) φ :=
    HasDerivAt.const_mul (-√(2 / 3)) (hasDerivAt_id φ)
  have hE : HasDerivAt (fun s : ℝ => exp (-√(2 / 3) * s))
      (exp (-√(2 / 3) * φ) * (-√(2 / 3) * 1)) φ := HasDerivAt.exp h1
  have h3 := HasDerivAt.const_mul (2 * V₀ * √(2 / 3)) (HasDerivAt.mul hE (HasDerivAt.const_sub 1 hE))
  rw [e]
  refine h3.congr_deriv ?_
  have : 2 * V₀ * √(2 / 3) * (exp (-√(2 / 3) * φ) * (-√(2 / 3) * 1) * (1 - exp (-√(2 / 3) * φ))
        + exp (-√(2 / 3) * φ) * -(exp (-√(2 / 3) * φ) * (-√(2 / 3) * 1)))
      = 2 * √(2 / 3) ^ 2 * V₀ * exp (-√(2 / 3) * φ) * (2 * exp (-√(2 / 3) * φ) - 1) := by ring
  rw [this, ha]
  ring

/-- **Slow-roll parameters of the `R²` potential, exactly** (docstring of
`modules/cosmology.py`: "epsilon = 4 / (3 (x - 1)^2), eta = -4 (x - 2) / (3 (x - 1)^2)").  With `x = e^{√(2/3) φ}` and `φ > 0`:
`ε = ½ (V'/V)² = 4/(3 (x - 1)²)` and `η = V''/V = -4 (x - 2)/(3 (x - 1)²)`. -/
theorem slow_roll_parameters (V₀ φ : ℝ) (hV : V₀ ≠ 0) (hφ : 0 < φ) :
    1 / 2 * (deriv (potential V₀) φ / potential V₀ φ) ^ 2
        = 4 / (3 * (exp (√(2 / 3) * φ) - 1) ^ 2) ∧
      deriv (deriv (potential V₀)) φ / potential V₀ φ
        = -4 * (exp (√(2 / 3) * φ) - 2) / (3 * (exp (√(2 / 3) * φ) - 1) ^ 2) := by
  have ha0 : 0 < √(2 / 3) := Real.sqrt_pos.mpr (by norm_num)
  have ha : √(2 / 3) ^ 2 = 2 / 3 := Real.sq_sqrt (by norm_num)
  have hx : 1 < exp (√(2 / 3) * φ) := by
    rw [← Real.exp_zero]
    exact Real.exp_lt_exp.mpr (mul_pos ha0 hφ)
  have hE : exp (-√(2 / 3) * φ) = (exp (√(2 / 3) * φ))⁻¹ := by
    rw [neg_mul, Real.exp_neg]
  rw [(potential_hasDerivAt V₀ φ).deriv, (deriv_potential_hasDerivAt V₀ φ).deriv]
  unfold potential
  rw [hE]
  set x := exp (√(2 / 3) * φ) with hxdef
  have hx0 : x ≠ 0 := by linarith
  have hx1 : x - 1 ≠ 0 := by linarith
  constructor
  · field_simp
    rw [ha]
    ring
  · field_simp
    ring

/-- **Tilt and tensor ratio in terms of the field** (`tilt_and_tensor_ratio` in
`modules/cosmology.py`; inputs: `n_s = 1 - 6ε + 2η`, `r = 16ε`).
With the exact `ε`, `η` of `slow_roll_parameters` and `x = e^{√(2/3) φ} ≠ 1`:
`1 - n_s = 8 (x + 1)/(3 (x - 1)²)` and `r = 64/(3 (x - 1)²)`. -/
theorem tilt_and_tensor_ratio (x : ℝ) (hx : x ≠ 1) :
    1 - (1 - 6 * (4 / (3 * (x - 1) ^ 2)) + 2 * (-4 * (x - 2) / (3 * (x - 1) ^ 2)))
        = 8 * (x + 1) / (3 * (x - 1) ^ 2) ∧
      16 * (4 / (3 * (x - 1) ^ 2)) = 64 / (3 * (x - 1) ^ 2) := by
  have h : x - 1 ≠ 0 := sub_ne_zero.mpr hx
  constructor
  · field_simp
    ring
  · field_simp
    ring

/-- **`1 - 2/N` and `12/N²` are leading order in `1/N`** (README row P7: "to leading order
n_s = 1 − 2/N, r = 12/N²"; docstring of `modules/cosmology.py`).  Write `N = (3/4) x`,
`x = e^{√(2/3) φ}`.  Then for `N > 3/4`, exactly,
`1 - n_s = (2/N) (1 + 3/(4N))/(1 - 3/(4N))²` and `r = (12/N²)/(1 - 3/(4N))²`.  Both exceed the
leading-order values `2/N` and `12/N²`. -/
theorem tilt_and_tensor_ratio_in_efolds (N : ℝ) (hN : 3 / 4 < N) :
    8 * (4 * N / 3 + 1) / (3 * (4 * N / 3 - 1) ^ 2)
        = 2 / N * ((1 + 3 / (4 * N)) / (1 - 3 / (4 * N)) ^ 2) ∧
      64 / (3 * (4 * N / 3 - 1) ^ 2) = 12 / N ^ 2 / (1 - 3 / (4 * N)) ^ 2 ∧
      2 / N < 8 * (4 * N / 3 + 1) / (3 * (4 * N / 3 - 1) ^ 2) ∧
      12 / N ^ 2 < 64 / (3 * (4 * N / 3 - 1) ^ 2) := by
  have hN0 : 0 < N := by linarith
  have h1 : 4 * N / 3 - 1 ≠ 0 := by
    have : 0 < 4 * N / 3 - 1 := by linarith
    exact this.ne'
  have h2 : 1 - 3 / (4 * N) ≠ 0 := by
    have : 3 / (4 * N) < 1 := by
      rw [div_lt_one (by linarith)]
      linarith
    exact (by linarith : (0 : ℝ) < 1 - 3 / (4 * N)).ne'
  have e1 : 8 * (4 * N / 3 + 1) / (3 * (4 * N / 3 - 1) ^ 2)
      = 2 / N * ((1 + 3 / (4 * N)) / (1 - 3 / (4 * N)) ^ 2) := by
    field_simp
    ring
  have e2 : 64 / (3 * (4 * N / 3 - 1) ^ 2) = 12 / N ^ 2 / (1 - 3 / (4 * N)) ^ 2 := by
    field_simp
    ring
  have hpos : 0 < 4 * N - 3 := by linarith
  have e3 : 8 * (4 * N / 3 + 1) / (3 * (4 * N / 3 - 1) ^ 2) - 2 / N
      = 18 * (4 * N - 1) / (N * (4 * N - 3) ^ 2) := by
    have h3 : 4 * N - 3 ≠ 0 := hpos.ne'
    field_simp
    ring
  have e4 : 64 / (3 * (4 * N / 3 - 1) ^ 2) - 12 / N ^ 2
      = 36 * (8 * N - 3) / (N ^ 2 * (4 * N - 3) ^ 2) := by
    have h3 : 4 * N - 3 ≠ 0 := hpos.ne'
    field_simp
    ring
  refine ⟨e1, e2, ?_, ?_⟩
  · have : 0 < 18 * (4 * N - 1) / (N * (4 * N - 3) ^ 2) :=
      div_pos (by nlinarith) (mul_pos hN0 (pow_pos hpos 2))
    linarith
  · have : 0 < 36 * (8 * N - 3) / (N ^ 2 * (4 * N - 3) ^ 2) :=
      div_pos (by nlinarith) (mul_pos (pow_pos hN0 2) (pow_pos hpos 2))
    linarith

/-- **... and they are the limits**: `N (1 - n_s) → 2` and `N² r → 12` as `N → ∞`. -/
theorem tilt_and_tensor_ratio_limits :
    Tendsto (fun N : ℝ => N * (8 * (4 * N / 3 + 1) / (3 * (4 * N / 3 - 1) ^ 2))) atTop (𝓝 2) ∧
      Tendsto (fun N : ℝ => N ^ 2 * (64 / (3 * (4 * N / 3 - 1) ^ 2))) atTop (𝓝 12) := by
  have hinv : Tendsto (fun N : ℝ => 3 / (4 * N)) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_id.const_mul_atTop (by norm_num : (0 : ℝ) < 4))
  have hden : Tendsto (fun N : ℝ => (1 - 3 / (4 * N)) ^ 2) atTop (𝓝 ((1 - 0) ^ 2)) :=
    (tendsto_const_nhds.sub hinv).pow 2
  have hA : Tendsto (fun N : ℝ => 2 * ((1 + 3 / (4 * N)) / (1 - 3 / (4 * N)) ^ 2)) atTop
      (𝓝 (2 * ((1 + 0) / (1 - 0) ^ 2))) :=
    Tendsto.const_mul 2 (Tendsto.div (tendsto_const_nhds.add hinv) hden (by norm_num))
  have hB : Tendsto (fun N : ℝ => 12 / (1 - 3 / (4 * N)) ^ 2) atTop (𝓝 (12 / (1 - 0) ^ 2)) :=
    Tendsto.div tendsto_const_nhds hden (by norm_num)
  constructor
  · have h := hA.congr' (f₂ := fun N : ℝ => N * (8 * (4 * N / 3 + 1) / (3 * (4 * N / 3 - 1) ^ 2))) (by
      filter_upwards [eventually_gt_atTop (3 / 4 : ℝ)] with N hN
      rw [(tilt_and_tensor_ratio_in_efolds N hN).1]
      have hN0 : N ≠ 0 := by linarith
      field_simp)
    simpa using h
  · have h := hB.congr' (f₂ := fun N : ℝ => N ^ 2 * (64 / (3 * (4 * N / 3 - 1) ^ 2))) (by
      filter_upwards [eventually_gt_atTop (3 / 4 : ℝ)] with N hN
      rw [(tilt_and_tensor_ratio_in_efolds N hN).2.1]
      have hN0 : N ≠ 0 := by linarith
      field_simp)
    simpa using h

/-- `√6 = 3 √(2/3)`. -/
theorem sqrt_six : √6 = 3 * √(2 / 3) := by
  rw [show (6 : ℝ) = 3 ^ 2 * (2 / 3) by norm_num, Real.sqrt_mul (by norm_num),
    Real.sqrt_sq (by norm_num)]

/-- The derivative of `(3/4) e^{√(2/3) φ} - (√6/4) φ`, written out. -/
theorem efoldsPrimitive_hasDerivAt (φ : ℝ) :
    HasDerivAt (fun s : ℝ => 3 / 4 * exp (√(2 / 3) * s) - √6 / 4 * s)
      (3 / 4 * (exp (√(2 / 3) * φ) * (√(2 / 3) * 1)) - √6 / 4 * 1) φ := by
  have h1 : HasDerivAt (fun s : ℝ => √(2 / 3) * s) (√(2 / 3) * 1) φ :=
    HasDerivAt.const_mul (√(2 / 3)) (hasDerivAt_id φ)
  exact HasDerivAt.sub (HasDerivAt.const_mul (3 / 4) (HasDerivAt.exp h1))
    (HasDerivAt.const_mul (√6 / 4) (hasDerivAt_id φ))

/-- **An antiderivative of `V/V'`** (input: `dN/dφ = V/V'`).  For the `R²` potential and `φ > 0`,
`d/dφ [(3/4) e^{√(2/3) φ} - (√6/4) φ] = V/V'`. -/
theorem efolds_antiderivative (V₀ φ : ℝ) (hV : V₀ ≠ 0) (hφ : 0 < φ) :
    HasDerivAt (fun s : ℝ => 3 / 4 * exp (√(2 / 3) * s) - √6 / 4 * s)
      (potential V₀ φ / deriv (potential V₀) φ) φ := by
  have ha0 : 0 < √(2 / 3) := Real.sqrt_pos.mpr (by norm_num)
  have ha : √(2 / 3) ^ 2 = 2 / 3 := Real.sq_sqrt (by norm_num)
  have hx : 1 < exp (√(2 / 3) * φ) := by
    rw [← Real.exp_zero]
    exact Real.exp_lt_exp.mpr (mul_pos ha0 hφ)
  have hE : exp (-√(2 / 3) * φ) = (exp (√(2 / 3) * φ))⁻¹ := by
    rw [neg_mul, Real.exp_neg]
  refine (efoldsPrimitive_hasDerivAt φ).congr_deriv ?_
  rw [(potential_hasDerivAt V₀ φ).deriv]
  unfold potential
  rw [hE, sqrt_six]
  set x := exp (√(2 / 3) * φ) with hxdef
  set a := √(2 / 3) with hadef
  have hx0 : x ≠ 0 := by linarith
  have hx1 : x - 1 ≠ 0 := by linarith
  have ha' : a ≠ 0 := ha0.ne'
  field_simp
  rw [ha]
  ring

/-- **The number of e-folds** (docstring of `modules/cosmology.py`:
"N = (3/4) [(x - ln x) - (x_end - ln x_end)]").  Between two positive field values,
`∫ V/V' dφ = (3/4) [(x - ln x) - (x_e - ln x_e)]` with `x = e^{√(2/3) φ}`, `x_e = e^{√(2/3) φ_e}`.
So `N` equals `(3/4) x` only up to the logarithm and a constant from the end of inflation. -/
theorem efolds_integral (V₀ φe φ : ℝ) (hV : V₀ ≠ 0) (hφe : 0 < φe) (hφ : 0 < φ) :
    ∫ s in φe..φ, potential V₀ s / deriv (potential V₀) s
      = 3 / 4 * ((exp (√(2 / 3) * φ) - log (exp (√(2 / 3) * φ)))
          - (exp (√(2 / 3) * φe) - log (exp (√(2 / 3) * φe)))) := by
  have hpos : ∀ s ∈ Set.uIcc φe φ, 0 < s := fun s hs => lt_of_lt_of_le (lt_min hφe hφ) hs.1
  have hder : ∀ s ∈ Set.uIcc φe φ,
      HasDerivAt (fun s : ℝ => 3 / 4 * exp (√(2 / 3) * s) - √6 / 4 * s)
        (potential V₀ s / deriv (potential V₀) s) s :=
    fun s hs => efolds_antiderivative V₀ s hV (hpos s hs)
  have hcont : ContinuousOn (fun s : ℝ => potential V₀ s / deriv (potential V₀) s)
      (Set.uIcc φe φ) := by
    have hg : Continuous (fun s : ℝ => 3 / 4 * (exp (√(2 / 3) * s) * (√(2 / 3) * 1)) - √6 / 4 * 1) := by
      fun_prop
    refine hg.continuousOn.congr ?_
    intro s hs
    exact (hder s hs).unique (efoldsPrimitive_hasDerivAt s)
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hder hcont.intervalIntegrable,
    Real.log_exp, Real.log_exp, sqrt_six]
  ring

/-- **The end of inflation** (docstring of `modules/cosmology.py`: "x_end = 1 + 2/sqrt(3)
(epsilon = 1)").  For `x > 1` the slow-roll parameter `ε = 4/(3 (x - 1)²)` equals `1` exactly at
`x = 1 + 2/√3`. -/
theorem end_of_inflation (x : ℝ) (hx : 1 < x) : 4 / (3 * (x - 1) ^ 2) = 1 ↔ x = 1 + 2 / √3 := by
  have h3 : 0 < √3 := Real.sqrt_pos.mpr (by norm_num)
  have h3sq : √3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have hx1 : 0 < x - 1 := by linarith
  constructor
  · intro h
    have h2 : (x - 1) ^ 2 = (2 / √3) ^ 2 := by
      rw [div_pow, h3sq]
      have hne : 3 * (x - 1) ^ 2 ≠ 0 := by positivity
      rw [div_eq_one_iff_eq hne] at h
      linarith
    rcases sq_eq_sq_iff_eq_or_eq_neg.mp h2 with h' | h'
    · linarith
    · have : 0 < 2 / √3 := by positivity
      linarith
  · intro h
    have h' : x - 1 = 2 / √3 := by linarith
    rw [h', div_pow, h3sq]
    norm_num

/-- **The field value is determined by `N`** (`field_at` in `modules/cosmology.py` solves
`x - ln x = const` by bisection): `x - ln x` is strictly increasing for `x ≥ 1`, so the root is
unique. -/
theorem efolds_strictMonoOn : StrictMonoOn (fun x : ℝ => x - log x) (Set.Ici 1) := by
  intro x hx y _ hxy
  have hx1 : (1 : ℝ) ≤ x := hx
  have hx0 : 0 < x := by linarith
  have hy0 : 0 < y := by linarith
  have hq : 1 < y / x := (one_lt_div hx0).mpr hxy
  have hlog : log (y / x) < y / x - 1 := Real.log_lt_sub_one_of_pos (by positivity) hq.ne'
  rw [Real.log_div hy0.ne' hx0.ne'] at hlog
  have hle : y / x - 1 ≤ y - x := by
    rw [div_sub_one hx0.ne', div_le_iff₀ hx0]
    nlinarith
  show x - log x < y - log y
  linarith

end Fluid4D.Inflation
