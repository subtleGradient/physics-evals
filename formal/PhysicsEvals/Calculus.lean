import Mathlib

/-!
# Small derivative facts used by several theories' proofs

Nothing here is a definition that a statement depends on; these are helper
lemmas for `Theories/*/Solution.lean`.
-/

namespace PhysicsEvals

theorem hasDerivAt_one_sub_mul (k x : ℝ) : HasDerivAt (fun w : ℝ => 1 - k * w) (-k) x := by
  have h := ((hasDerivAt_id' x).const_mul k).const_sub 1
  simpa using h

theorem hasDerivAt_inv_one_sub_mul (k x : ℝ) (hx : 1 - k * x ≠ 0) :
    HasDerivAt (fun w : ℝ => 1 / (1 - k * w)) (k / (1 - k * x) ^ 2) x := by
  have h := (hasDerivAt_one_sub_mul k x).inv hx
  convert h using 1
  · ext w; simp
  · ring

theorem hasDerivAt_one_sub_sq (x : ℝ) :
    HasDerivAt (fun w : ℝ => (1 - w) ^ 2) (-(2 * (1 - x))) x := by
  have h := (hasDerivAt_one_sub_mul 1 x).pow 2
  convert h using 1
  · ext w; simp
  · simp

theorem hasDerivAt_one_sub_two_mul (x : ℝ) : HasDerivAt (fun w : ℝ => 1 - 2 * w) (-2) x :=
  hasDerivAt_one_sub_mul 2 x

theorem hasDerivAt_inv_one_sub_two_mul_zero : HasDerivAt (fun w : ℝ => 1 / (1 - 2 * w)) 2 0 := by
  have h := hasDerivAt_inv_one_sub_mul 2 0 (by norm_num)
  convert h using 1
  norm_num

end PhysicsEvals
