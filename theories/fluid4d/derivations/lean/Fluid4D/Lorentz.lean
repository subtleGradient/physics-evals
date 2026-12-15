module

public import Mathlib

/-!
# Null tests: the two-way speed of light (Lorentz pack)

`fluid4d` and `fluid3d-river` answer the Lorentz pack with the formulas of
`theories/status-quo/modules/lorentz.py` and `theories/ether-lorentz/modules/lorentz.py`;
`fluid3d-sink` with those of `theories/ether-rigid/modules/lorentz.py`.  The docstrings of
`light_speed_anisotropy` there contain a short calculation.  This file checks it.

Setting (from those docstrings): light has speed `c` in a frame S; the laboratory moves through S
at `v = b c`; matter is invariant under a Lorentz group with limiting speed `r c`, so a rod of
rest length `L` lying along the motion has length `L √(1 - b²/r²)` in S and co-moving clocks run
slow by the same factor.  `r = 1` is relativity (and the river and the four-dimensional fluid);
`r → ∞` is rigid rods and absolute time (the sink).

**Assumed, not derived here**: the contraction and the clock rate just stated.  They are what
"matter is made of waves with characteristic speed `r c`" is taken to mean; the file checks the
kinematics that follows.
-/

@[expose] public section

namespace Fluid4D.Lorentz

open Real Filter Topology

/-- `q² = (1 - b²)/(1 - b²/r²)`, the quantity of the module docstrings. -/
noncomputable def qSq (b r : ℝ) : ℝ := (1 - b ^ 2) / (1 - b ^ 2 / r ^ 2)

/-- The answer of `lorentz.light_speed_anisotropy`: `q - q²`, the difference of the two-way speeds
of light across and along the motion, in units of `c`. -/
noncomputable def anisotropy (b r : ℝ) : ℝ := √(qSq b r) - qSq b r

/-! ## Where the formula comes from -/

/-- **Round trip along the motion**: light chasing the far end of a rod of length `ℓ` (in S) that
moves at `b c` takes `ℓ/(c - b c)` out and `ℓ/(c + b c)` back, in total `2ℓ/(c (1 - b²))`.  With
`ℓ = L √(1 - b²/r²)` this is the docstring's `T_par`. -/
theorem round_trip_parallel (c ℓ b : ℝ) (hc : 0 < c) (hb : b ^ 2 < 1) :
    ℓ / (c - b * c) + ℓ / (c + b * c) = 2 * ℓ / (c * (1 - b ^ 2)) := by
  have hb1 : b < 1 := by nlinarith
  have hb2 : -1 < b := by nlinarith
  have h1 : 1 - b ≠ 0 := (by linarith : (0 : ℝ) < 1 - b).ne'
  have h2 : 1 + b ≠ 0 := (by linarith : (0 : ℝ) < 1 + b).ne'
  rw [show c - b * c = c * (1 - b) by ring, show c + b * c = c * (1 + b) by ring,
    show 1 - b ^ 2 = (1 - b) * (1 + b) by ring]
  field_simp
  ring

/-- **Round trip across the motion**: light going to a mirror at transverse distance `L` and back
while the laboratory advances `b c T` travels two hypotenuses, `(c T/2)² = L² + (b c T/2)²`;
hence `T = 2L/(c √(1 - b²))`, the docstring's `T_perp`. -/
theorem round_trip_perpendicular (c L b T : ℝ) (hc : 0 < c) (hL : 0 < L) (hb : b ^ 2 < 1)
    (hT : 0 < T) (hpyth : (c * T / 2) ^ 2 = L ^ 2 + (b * c * T / 2) ^ 2) :
    T = 2 * L / (c * √(1 - b ^ 2)) := by
  have hs : 0 < √(1 - b ^ 2) := Real.sqrt_pos.mpr (by linarith)
  have hs2 : √(1 - b ^ 2) ^ 2 = 1 - b ^ 2 := Real.sq_sqrt (by linarith)
  rw [eq_div_iff (mul_pos hc hs).ne']
  have hsq : (T * (c * √(1 - b ^ 2))) ^ 2 = (2 * L) ^ 2 := by
    rw [mul_pow, mul_pow, hs2]
    linarith
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp hsq with h | h
  · exact h
  · have : 0 < T * (c * √(1 - b ^ 2)) := mul_pos hT (mul_pos hc hs)
    linarith

/-- **What the laboratory reads** (docstring of `light_speed_anisotropy`: "the two-way speeds read
off the rod and the clock are c q² along and c q across the motion").  The laboratory divides the
rod's rest length `2L` by the round-trip time shown on its own clock, which runs slow by
`√(1 - b²/r²)`.  With `T_par = 2 L √(1 - b²/r²)/(c (1 - b²))` and `T_perp = 2L/(c √(1 - b²))` the
two readings are `c q²` and `c q`.  Hypotheses: `c, L > 0`, `b² < 1` and `b² < r²` (the laboratory
is slower than light and than the limiting speed of matter). -/
theorem two_way_speeds (c L b r : ℝ) (hc : 0 < c) (hL : 0 < L) (hb : b ^ 2 < 1)
    (hbr : b ^ 2 < r ^ 2) :
    2 * L / (2 * L * √(1 - b ^ 2 / r ^ 2) / (c * (1 - b ^ 2)) * √(1 - b ^ 2 / r ^ 2))
        = c * qSq b r ∧
      2 * L / (2 * L / (c * √(1 - b ^ 2)) * √(1 - b ^ 2 / r ^ 2)) = c * √(qSq b r) := by
  have hr2 : 0 < r ^ 2 := lt_of_le_of_lt (sq_nonneg b) hbr
  have hk0 : 0 < 1 - b ^ 2 / r ^ 2 := by
    rw [sub_pos, div_lt_one hr2]
    exact hbr
  have hk : 0 < √(1 - b ^ 2 / r ^ 2) := Real.sqrt_pos.mpr hk0
  have hk2 : √(1 - b ^ 2 / r ^ 2) ^ 2 = 1 - b ^ 2 / r ^ 2 := Real.sq_sqrt hk0.le
  have hs0 : 0 < 1 - b ^ 2 := by linarith
  have hs : 0 < √(1 - b ^ 2) := Real.sqrt_pos.mpr hs0
  unfold qSq
  constructor
  · conv_rhs => rw [← hk2]
    field_simp
  · rw [Real.sqrt_div hs0.le]
    field_simp

/-- **From the round trips to the answer** (the whole calculation of the docstring of
`light_speed_anisotropy` in one statement).  Let the rod along the motion have length
`L √(1 - b²/r²)` in S, let `T_par` be the time light takes to chase its far end and return, let
`T_perp > 0` be the round-trip time across the motion (two hypotenuses), and let the laboratory
clock run slow by `√(1 - b²/r²)`.  Then the difference of the two-way speeds the laboratory reads,
across minus along, is `c (q - q²)`. -/
theorem anisotropy_from_round_trips (c L b r Tpar Tperp : ℝ) (hc : 0 < c) (hL : 0 < L)
    (hb : b ^ 2 < 1) (hbr : b ^ 2 < r ^ 2)
    (hpar : Tpar = L * √(1 - b ^ 2 / r ^ 2) / (c - b * c) + L * √(1 - b ^ 2 / r ^ 2) / (c + b * c))
    (hTperp : 0 < Tperp) (hperp : (c * Tperp / 2) ^ 2 = L ^ 2 + (b * c * Tperp / 2) ^ 2) :
    2 * L / (Tperp * √(1 - b ^ 2 / r ^ 2)) - 2 * L / (Tpar * √(1 - b ^ 2 / r ^ 2))
      = c * anisotropy b r := by
  obtain ⟨h1, h2⟩ := two_way_speeds c L b r hc hL hb hbr
  have hT1 : Tpar = 2 * L * √(1 - b ^ 2 / r ^ 2) / (c * (1 - b ^ 2)) := by
    rw [hpar, round_trip_parallel c _ b hc hb]
    ring
  have hT2 := round_trip_perpendicular c L b Tperp hc hL hb hTperp hperp
  unfold anisotropy
  rw [hT1, hT2, h1, h2]
  ring

/-! ## The answer and its two limits -/

/-- The modules compute `1 - q²` as `b² (1 - 1/r²)/(1 - b²/r²)` (function `one_minus_q_squared`).
Correct whenever `r ≠ 0` and `b² ≠ r²`. -/
theorem one_minus_qSq (b r : ℝ) (hr : r ≠ 0) (hbr : b ^ 2 ≠ r ^ 2) :
    1 - qSq b r = b ^ 2 * (1 - 1 / r ^ 2) / (1 - b ^ 2 / r ^ 2) := by
  have hr2 : r ^ 2 ≠ 0 := pow_ne_zero 2 hr
  have hk : 1 - b ^ 2 / r ^ 2 ≠ 0 := by
    intro h
    apply hbr
    field_simp at h
    linarith
  unfold qSq
  field_simp
  ring

/-- The modules return `q (1 - q²)/(1 + q)` (`value = q * small / (1.0 + q)`), which avoids the
cancellation in `q - q²`.  The two agree for every `q ≥ 0`. -/
theorem anisotropy_as_computed (q : ℝ) (hq : 0 ≤ q) : q * (1 - q ^ 2) / (1 + q) = q - q ^ 2 := by
  have h : 1 + q ≠ 0 := by linarith
  field_simp
  ring

/-- **Relativity: nothing to see** (fluid4d README row P2, "Motion through it is undetectable";
fluid3d-river README, first row; docstring "For r = 1, q = 1").  If matter and light share one
limiting speed, `r = 1`, the anisotropy vanishes at every laboratory speed `b² ≠ 1`. -/
theorem anisotropy_vanishes_for_one_cone (b : ℝ) (hb : b ^ 2 ≠ 1) : anisotropy b 1 = 0 := by
  have h : 1 - b ^ 2 ≠ 0 := fun h => hb (by linarith)
  have hq : qSq b 1 = 1 := by
    unfold qSq
    rw [one_pow, div_one, div_self h]
  unfold anisotropy
  rw [hq]
  simp

/-- **Rigid rods and absolute time** (fluid3d-sink README, row "motion through the fluid";
`two_way_anisotropy` in `theories/ether-rigid/modules/lorentz.py`).  As `r → ∞` the anisotropy
tends to `√(1 - b²) - (1 - b²)`, the Michelson–Morley value for a rigid interferometer. -/
theorem anisotropy_tendsto_rigid (b : ℝ) :
    Tendsto (fun r : ℝ => anisotropy b r) atTop (𝓝 (√(1 - b ^ 2) - (1 - b ^ 2))) := by
  have h1 : Tendsto (fun r : ℝ => b ^ 2 / r ^ 2) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_pow_atTop two_ne_zero)
  have h2 : Tendsto (fun r : ℝ => qSq b r) atTop (𝓝 ((1 - b ^ 2) / (1 - 0))) :=
    Tendsto.div tendsto_const_nhds (tendsto_const_nhds.sub h1) (by norm_num)
  rw [sub_zero, div_one] at h2
  have h3 : Tendsto (fun r : ℝ => √(qSq b r)) atTop (𝓝 (√(1 - b ^ 2))) :=
    (Real.continuous_sqrt.tendsto _).comp h2
  exact h3.sub h2

/-- **The rigid value is of order `b²` and not zero** (fluid3d-sink README: "detectable at order
(v/c)²").  For `0 < b < 1` the limit `√(1 - b²) - (1 - b²)` equals `s b²/(1 + s)` with
`s = √(1 - b²)` (the form used by `ether-rigid`) and lies strictly between `(b²/2) √(1 - b²)` and
`b²/2`. -/
theorem rigid_anisotropy_order (b : ℝ) (hb0 : 0 < b) (hb1 : b < 1) :
    √(1 - b ^ 2) - (1 - b ^ 2) = √(1 - b ^ 2) * b ^ 2 / (1 + √(1 - b ^ 2)) ∧
      b ^ 2 / 2 * √(1 - b ^ 2) < √(1 - b ^ 2) - (1 - b ^ 2) ∧
      √(1 - b ^ 2) - (1 - b ^ 2) < b ^ 2 / 2 := by
  have hb2 : 0 < b ^ 2 := by positivity
  have hlt : b ^ 2 < 1 := by nlinarith
  have hs0 : 0 < √(1 - b ^ 2) := Real.sqrt_pos.mpr (by linarith)
  have hs2 : √(1 - b ^ 2) ^ 2 = 1 - b ^ 2 := Real.sq_sqrt (by linarith)
  have hs1 : √(1 - b ^ 2) < 1 := by nlinarith
  set s := √(1 - b ^ 2) with hs
  have hb : b ^ 2 = 1 - s ^ 2 := by linarith
  have e : s - (1 - b ^ 2) = s * b ^ 2 / (1 + s) := by
    rw [hb]
    field_simp
    ring
  refine ⟨e, ?_, ?_⟩
  · rw [e, lt_div_iff₀ (by linarith)]
    nlinarith [mul_pos hb2 hs0]
  · rw [e, div_lt_iff₀ (by linarith)]
    nlinarith

/-- **Two-laser resonance** (docstring of `doppler_two_laser_resonance` in
`theories/status-quo/modules/lorentz.py`): an ion moving at `b` with `γ² (1 - b²) = 1` is resonant
with a co-propagating laser when `ν₁ = ν_p γ (1 - b)` and with a counter-propagating one when
`ν₂ = ν_a γ (1 + b)`; then the product of the laser frequencies equals the product of the rest
frequencies, whatever `b` is.  This is the formula the module returns (`ν_a = ν₁ ν₂/ν_p`). -/
theorem doppler_product (νp νa ν₁ ν₂ γ b : ℝ) (hγ : γ ^ 2 * (1 - b ^ 2) = 1)
    (h₁ : ν₁ = νp * γ * (1 - b)) (h₂ : ν₂ = νa * γ * (1 + b)) : νp * νa = ν₁ * ν₂ := by
  rw [h₁, h₂]
  calc νp * νa = νp * νa * (γ ^ 2 * (1 - b ^ 2)) := by rw [hγ, mul_one]
    _ = νp * γ * (1 - b) * (νa * γ * (1 + b)) := by ring

end Fluid4D.Lorentz
