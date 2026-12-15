module

public import Mathlib

/-!
# The defect density of a strained continuum is linearized curvature

`derivations/01_incompatibility_is_curvature.py` checks with computer algebra that Kröner's
incompatibility tensor of a strain field `e` in three dimensions,
`inc(e)_ij = ε_ikl ε_jmn ∂_k ∂_m e_ln`, equals the Einstein tensor of the metric `δ + 2e` to first
order in `e`.

**What is proved here.**  Both sides are linear in the second derivatives of `e`.  The identity
between `inc(e)` and the *textbook expression* for the linearized Einstein tensor,
`G⁽¹⁾_ij = R⁽¹⁾_ij - ½ δ_ij R⁽¹⁾` with
`R⁽¹⁾_ij = ½ (∂_k∂_i h_jk + ∂_k∂_j h_ik - ∂_k∂_k h_ij - ∂_i∂_j h_kk)` and `h = 2e`, is proved

* as an identity on second-derivative jets (any array `D k m l n` symmetric in `(k, m)` and in
  `(l, n)`), and
* for actual twice continuously differentiable symmetric fields on `ℝ³`, the symmetry of mixed
  partial derivatives coming from Mathlib.

Also proved: the incompatibility of a strain that derives from a displacement is zero, and the
incompatibility is divergence-free (the linearized contracted Bianchi identity).

**What is not proved here.**  That the textbook expression *is* the first-order part of the
Einstein tensor built from Christoffel symbols of `δ + 2e`.  That linearization is what the sympy
script does from the definitions; here the expression is a definition (`linEinstein`).  Also not
proved: the converse of the compatibility statement (zero incompatibility implies a displacement
exists, on a simply connected region).
-/

@[expose] public section

namespace Fluid4D.Incompatibility

open Finset

/-- The Levi-Civita symbol on three indices. -/
def leviCivita : Fin 3 → Fin 3 → Fin 3 → ℝ
  | 0, 1, 2 => 1
  | 1, 2, 0 => 1
  | 2, 0, 1 => 1
  | 0, 2, 1 => -1
  | 2, 1, 0 => -1
  | 1, 0, 2 => -1
  | _, _, _ => 0

/-- The symbol is what its name says: `ε₀₁₂ = 1` and it changes sign under exchange of the first
two or the last two indices. -/
theorem leviCivita_spec :
    leviCivita 0 1 2 = 1 ∧ (∀ i j k, leviCivita j i k = -leviCivita i j k) ∧
      (∀ i j k, leviCivita i k j = -leviCivita i j k) := by
  refine ⟨rfl, ?_, ?_⟩ <;> intro i j k <;> fin_cases i <;> fin_cases j <;> fin_cases k <;>
    simp [leviCivita]

/-- Kröner's incompatibility `inc_ij = ε_ikl ε_jmn ∂_k ∂_m e_ln`, written on the array of second
derivatives `D k m l n = ∂_k ∂_m e_ln`. -/
def inc (D : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ) (i j : Fin 3) : ℝ :=
  ∑ k, ∑ l, ∑ m, ∑ n, leviCivita i k l * leviCivita j m n * D k m l n

/-- Linearized Ricci tensor of the metric `δ + h` in Cartesian coordinates, on the array
`H k m l n = ∂_k ∂_m h_ln`:
`R⁽¹⁾_ij = ½ Σ_k (∂_k∂_i h_jk + ∂_k∂_j h_ik - ∂_k∂_k h_ij - ∂_i∂_j h_kk)`. -/
def linRicci (H : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ) (i j : Fin 3) : ℝ :=
  1 / 2 * ∑ k, (H k i j k + H k j i k - H k k i j - H i j k k)

/-- Linearized scalar curvature: `R⁽¹⁾ = Σ_kl (∂_k∂_l h_kl - ∂_k∂_k h_ll)`. -/
def linScalar (H : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ) : ℝ :=
  ∑ k, ∑ l, (H k l k l - H k k l l)

/-- Linearized Einstein tensor: `G⁽¹⁾_ij = R⁽¹⁾_ij - ½ δ_ij R⁽¹⁾`. -/
def linEinstein (H : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ) (i j : Fin 3) : ℝ :=
  linRicci H i j - (if i = j then 1 else 0) * linScalar H / 2

/-- The linearized scalar curvature is the trace of the linearized Ricci tensor (a check that the
two definitions above belong together). -/
theorem linScalar_eq_trace (H : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ)
    (hkm : ∀ k m l n, H k m l n = H m k l n) (hln : ∀ k m l n, H k m l n = H k m n l) :
    linScalar H = ∑ i, linRicci H i i := by
  simp only [linScalar, linRicci, Fin.sum_univ_three]
  linarith [
    hkm 0 1 0 0, hkm 0 1 0 1, hkm 0 1 0 2, hkm 0 1 1 0, hkm 0 1 1 1, hkm 0 1 1 2, hkm 0 1 2 0,
    hkm 0 1 2 1, hkm 0 1 2 2, hkm 0 2 0 0, hkm 0 2 0 1, hkm 0 2 0 2, hkm 0 2 1 0, hkm 0 2 1 1,
    hkm 0 2 1 2, hkm 0 2 2 0, hkm 0 2 2 1, hkm 0 2 2 2, hkm 1 2 0 0, hkm 1 2 0 1, hkm 1 2 0 2,
    hkm 1 2 1 0, hkm 1 2 1 1, hkm 1 2 1 2, hkm 1 2 2 0, hkm 1 2 2 1, hkm 1 2 2 2, hln 0 0 0 1,
    hln 0 0 0 2, hln 0 0 1 2, hln 0 1 0 1, hln 0 1 0 2, hln 0 1 1 2, hln 0 2 0 1, hln 0 2 0 2,
    hln 0 2 1 2, hln 1 0 0 1, hln 1 0 0 2, hln 1 0 1 2, hln 1 1 0 1, hln 1 1 0 2, hln 1 1 1 2,
    hln 1 2 0 1, hln 1 2 0 2, hln 1 2 1 2, hln 2 0 0 1, hln 2 0 0 2, hln 2 0 1 2, hln 2 1 0 1,
    hln 2 1 0 2, hln 2 1 1 2, hln 2 2 0 1, hln 2 2 0 2, hln 2 2 1 2]

/-- **Incompatibility is linearized curvature** (script
`derivations/01_incompatibility_is_curvature.py`; fluid4d README, "Runnable checks").  For every
array of second derivatives `D k m l n = ∂_k∂_m e_ln` that is symmetric in `(k, m)` (mixed partials
commute) and in `(l, n)` (the strain is symmetric), `inc(e)_ij` equals the linearized Einstein
tensor of `h = 2e`. -/
theorem incompatibility_eq_linearized_einstein (D : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ)
    (hkm : ∀ k m l n, D k m l n = D m k l n) (hln : ∀ k m l n, D k m l n = D k m n l)
    (i j : Fin 3) :
    inc D i j = linEinstein (fun k m l n => 2 * D k m l n) i j := by
  fin_cases i <;> fin_cases j <;>
    simp [inc, linEinstein, linRicci, linScalar, Fin.sum_univ_three, leviCivita] <;>
    linarith [
    hkm 0 1 0 0, hkm 0 1 0 1, hkm 0 1 0 2, hkm 0 1 1 0, hkm 0 1 1 1, hkm 0 1 1 2, hkm 0 1 2 0,
    hkm 0 1 2 1, hkm 0 1 2 2, hkm 0 2 0 0, hkm 0 2 0 1, hkm 0 2 0 2, hkm 0 2 1 0, hkm 0 2 1 1,
    hkm 0 2 1 2, hkm 0 2 2 0, hkm 0 2 2 1, hkm 0 2 2 2, hkm 1 2 0 0, hkm 1 2 0 1, hkm 1 2 0 2,
    hkm 1 2 1 0, hkm 1 2 1 1, hkm 1 2 1 2, hkm 1 2 2 0, hkm 1 2 2 1, hkm 1 2 2 2, hln 0 0 0 1,
    hln 0 0 0 2, hln 0 0 1 2, hln 0 1 0 1, hln 0 1 0 2, hln 0 1 1 2, hln 0 2 0 1, hln 0 2 0 2,
    hln 0 2 1 2, hln 1 0 0 1, hln 1 0 0 2, hln 1 0 1 2, hln 1 1 0 1, hln 1 1 0 2, hln 1 1 1 2,
    hln 1 2 0 1, hln 1 2 0 2, hln 1 2 1 2, hln 2 0 0 1, hln 2 0 0 2, hln 2 0 1 2, hln 2 1 0 1,
    hln 2 1 0 2, hln 2 1 1 2, hln 2 2 0 1, hln 2 2 0 2, hln 2 2 1 2]

/-- **A strain that derives from a displacement has no defects.**  If
`e_ln = ½ (∂_l u_n + ∂_n u_l)` then `∂_k∂_m e_ln = ½ (T k m l n + T k m n l)` with
`T k m l n = ∂_k∂_m∂_l u_n` symmetric in its first three indices, and the incompatibility
vanishes.  (The script's docstring states the converse direction, "a strain that does not derive
from a displacement has a non-zero incompatibility"; that direction needs a simply connected
region and is not formalized.) -/
theorem incompatibility_of_compatible_strain (T : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ)
    (h12 : ∀ k m l n, T k m l n = T m k l n) (h23 : ∀ k m l n, T k m l n = T k l m n)
    (i j : Fin 3) :
    inc (fun k m l n => (T k m l n + T k m n l) / 2) i j = 0 := by
  fin_cases i <;> fin_cases j <;>
    simp [inc, Fin.sum_univ_three, leviCivita] <;>
    linarith [
    h12 0 1 0 0, h12 0 1 0 1, h12 0 1 0 2, h12 0 1 1 0, h12 0 1 1 1, h12 0 1 1 2, h12 0 1 2 0,
    h12 0 1 2 1, h12 0 1 2 2, h12 0 2 0 0, h12 0 2 0 1, h12 0 2 0 2, h12 0 2 1 0, h12 0 2 1 1,
    h12 0 2 1 2, h12 0 2 2 0, h12 0 2 2 1, h12 0 2 2 2, h12 1 2 0 0, h12 1 2 0 1, h12 1 2 0 2,
    h12 1 2 1 0, h12 1 2 1 1, h12 1 2 1 2, h12 1 2 2 0, h12 1 2 2 1, h12 1 2 2 2, h23 0 0 1 0,
    h23 0 0 1 1, h23 0 0 1 2, h23 0 0 2 0, h23 0 0 2 1, h23 0 0 2 2, h23 0 1 2 0, h23 0 1 2 1,
    h23 0 1 2 2, h23 1 0 1 0, h23 1 0 1 1, h23 1 0 1 2, h23 1 0 2 0, h23 1 0 2 1, h23 1 0 2 2,
    h23 1 1 2 0, h23 1 1 2 1, h23 1 1 2 2, h23 2 0 1 0, h23 2 0 1 1, h23 2 0 1 2, h23 2 0 2 0,
    h23 2 0 2 1, h23 2 0 2 2, h23 2 1 2 0, h23 2 1 2 1, h23 2 1 2 2]

/-- **The defect density is conserved identically** (the linearized contracted Bianchi identity;
it is why the source on the other side of `G = κ T` must be conserved).  With
`J i k m l n = ∂_i∂_k∂_m e_ln` symmetric in `(i, k)`, `Σ_i ∂_i inc(e)_ij = 0`. -/
theorem incompatibility_divergence_free (J : Fin 3 → Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ)
    (hik : ∀ i k m l n, J i k m l n = J k i m l n) (j : Fin 3) :
    ∑ i, inc (fun k m l n => J i k m l n) i j = 0 := by
  fin_cases j <;>
    simp [inc, Fin.sum_univ_three, leviCivita] <;>
    linarith [
    hik 0 1 0 0 0, hik 0 1 0 0 1, hik 0 1 0 0 2, hik 0 1 0 1 0, hik 0 1 0 1 1, hik 0 1 0 1 2,
    hik 0 1 0 2 0, hik 0 1 0 2 1, hik 0 1 0 2 2, hik 0 1 1 0 0, hik 0 1 1 0 1, hik 0 1 1 0 2,
    hik 0 1 1 1 0, hik 0 1 1 1 1, hik 0 1 1 1 2, hik 0 1 1 2 0, hik 0 1 1 2 1, hik 0 1 1 2 2,
    hik 0 1 2 0 0, hik 0 1 2 0 1, hik 0 1 2 0 2, hik 0 1 2 1 0, hik 0 1 2 1 1, hik 0 1 2 1 2,
    hik 0 1 2 2 0, hik 0 1 2 2 1, hik 0 1 2 2 2, hik 0 2 0 0 0, hik 0 2 0 0 1, hik 0 2 0 0 2,
    hik 0 2 0 1 0, hik 0 2 0 1 1, hik 0 2 0 1 2, hik 0 2 0 2 0, hik 0 2 0 2 1, hik 0 2 0 2 2,
    hik 0 2 1 0 0, hik 0 2 1 0 1, hik 0 2 1 0 2, hik 0 2 1 1 0, hik 0 2 1 1 1, hik 0 2 1 1 2,
    hik 0 2 1 2 0, hik 0 2 1 2 1, hik 0 2 1 2 2, hik 0 2 2 0 0, hik 0 2 2 0 1, hik 0 2 2 0 2,
    hik 0 2 2 1 0, hik 0 2 2 1 1, hik 0 2 2 1 2, hik 0 2 2 2 0, hik 0 2 2 2 1, hik 0 2 2 2 2,
    hik 1 2 0 0 0, hik 1 2 0 0 1, hik 1 2 0 0 2, hik 1 2 0 1 0, hik 1 2 0 1 1, hik 1 2 0 1 2,
    hik 1 2 0 2 0, hik 1 2 0 2 1, hik 1 2 0 2 2, hik 1 2 1 0 0, hik 1 2 1 0 1, hik 1 2 1 0 2,
    hik 1 2 1 1 0, hik 1 2 1 1 1, hik 1 2 1 1 2, hik 1 2 1 2 0, hik 1 2 1 2 1, hik 1 2 1 2 2,
    hik 1 2 2 0 0, hik 1 2 2 0 1, hik 1 2 2 0 2, hik 1 2 2 1 0, hik 1 2 2 1 1, hik 1 2 2 1 2,
    hik 1 2 2 2 0, hik 1 2 2 2 1, hik 1 2 2 2 2]

/-! ## The same statement for fields on ℝ³ -/

/-- The second partial derivative `∂_k ∂_m f` of a scalar function on `ℝ³` at `x`: the second
Fréchet derivative evaluated on the coordinate vectors `e_k` and `e_m`. -/
noncomputable def partial2 (f : (Fin 3 → ℝ) → ℝ) (k m : Fin 3) (x : Fin 3 → ℝ) : ℝ :=
  fderiv ℝ (fderiv ℝ f) x (Pi.single k 1) (Pi.single m 1)

/-- Mixed second partial derivatives of a twice continuously differentiable function commute
(from Mathlib's `ContDiffAt.isSymmSndFDerivAt`). -/
theorem partial2_comm (f : (Fin 3 → ℝ) → ℝ) (hf : ContDiff ℝ 2 f) (k m : Fin 3)
    (x : Fin 3 → ℝ) : partial2 f k m x = partial2 f m k x :=
  (hf.contDiffAt.isSymmSndFDerivAt (by simp)) _ _

/-- `∂_k ∂_m (c f) = c ∂_k ∂_m f`. -/
theorem partial2_const_mul (f : (Fin 3 → ℝ) → ℝ) (hf : ContDiff ℝ 2 f) (c : ℝ) (k m : Fin 3)
    (x : Fin 3 → ℝ) : partial2 (fun y => c * f y) k m x = c * partial2 f k m x := by
  have hd : Differentiable ℝ f := hf.differentiable (by norm_num)
  have h1 : fderiv ℝ (fun y => c * f y) = fun z => c • fderiv ℝ f z :=
    funext fun z => fderiv_const_mul (hd z) c
  have hd2 : DifferentiableAt ℝ (fderiv ℝ f) x :=
    ((hf.fderiv_right (m := 1) (by norm_num)).differentiable (by norm_num)) x
  unfold partial2
  rw [h1, fderiv_const_smul hd2 c]
  simp

/-- **Incompatibility is linearized curvature, for fields.**  Let `e` be a symmetric strain field
on `ℝ³` whose components are twice continuously differentiable.  Then at every point
`ε_ikl ε_jmn ∂_k∂_m e_ln` equals the linearized Einstein tensor of the metric perturbation
`h = 2e`. -/
theorem incompatibility_eq_linearized_einstein_field (e : (Fin 3 → ℝ) → Fin 3 → Fin 3 → ℝ)
    (hsymm : ∀ x l n, e x l n = e x n l) (hsmooth : ∀ l n, ContDiff ℝ 2 (fun x => e x l n))
    (x : Fin 3 → ℝ) (i j : Fin 3) :
    inc (fun k m l n => partial2 (fun y => e y l n) k m x) i j
      = linEinstein (fun k m l n => partial2 (fun y => 2 * e y l n) k m x) i j := by
  have h2 : (fun k m l n => partial2 (fun y => 2 * e y l n) k m x)
      = fun k m l n => 2 * partial2 (fun y => e y l n) k m x := by
    funext k m l n
    exact partial2_const_mul _ (hsmooth l n) 2 k m x
  rw [h2]
  refine incompatibility_eq_linearized_einstein _ ?_ ?_ i j
  · intro k m l n
    exact partial2_comm _ (hsmooth l n) k m x
  · intro k m l n
    have : (fun y => e y l n) = fun y => e y n l := funext fun y => hsymm y l n
    simp only [this]

end Fluid4D.Incompatibility
