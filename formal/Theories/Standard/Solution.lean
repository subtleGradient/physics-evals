import Theories.Standard.Defs
import PhysicsEvals.Calculus

/-!
# standard: proofs (untrusted; checked against `Challenge.lean` by comparator)
-/

namespace Theories.Standard

open PhysicsEvals Filter Topology

theorem computed : metric.ComputedBy metricQ := by
  intro w
  simp [metric, metricQ]

private theorem hasDerivAt_num (x : ℝ) : HasDerivAt (fun w : ℝ => 1 - w / 2) (-(1 / 2)) x := by
  have h := ((hasDerivAt_id' x).div_const 2).const_sub 1
  simpa using h

private theorem hasDerivAt_den (x : ℝ) : HasDerivAt (fun w : ℝ => 1 + w / 2) (1 / 2) x := by
  have h := ((hasDerivAt_id' x).div_const 2).const_add 1
  simpa using h

private theorem eventually_den_ne : ∀ᶠ w in 𝓝 (0 : ℝ), 1 + w / 2 ≠ 0 := by
  have hc : ContinuousAt (fun w : ℝ => 1 + w / 2) 0 := (hasDerivAt_den 0).continuousAt
  exact hc.eventually_ne (by norm_num)

theorem ppn : metric.SatisfiesPPN claim := by
  refine StaticMetric.satisfiesPPN_of_hasDerivAt
    (A' := fun w => -2 * (1 - w / 2) / (1 + w / 2) ^ 3) (a₂ := 4) (b₁ := 2) (c₁ := 2)
    (by simp [metric]) (by simp [metric]) (by simp [metric]) ?_ (by norm_num) ?_ ?_ ?_ ?_ ?_
  · filter_upwards [eventually_den_ne] with w hw
    have hw' : 2 + w ≠ 0 := by intro h; apply hw; linarith
    have h := (((hasDerivAt_num w).div (hasDerivAt_den w) hw).pow 2)
    show HasDerivAt (fun w : ℝ => ((1 - w / 2) / (1 + w / 2)) ^ 2) _ w
    convert h using 1
    simp only [Pi.div_apply, Nat.add_one_sub_one, pow_one]
    field_simp
    ring
  · have h := ((hasDerivAt_num (0 : ℝ)).const_mul (-2)).div ((hasDerivAt_den (0 : ℝ)).pow 3)
      (by norm_num)
    convert h using 1
    norm_num
  · have h := (hasDerivAt_den (0 : ℝ)).pow 4
    show HasDerivAt (fun w : ℝ => (1 + w / 2) ^ 4) 2 0
    convert h using 1
    norm_num
  · have h := (hasDerivAt_den (0 : ℝ)).pow 4
    show HasDerivAt (fun w : ℝ => (1 + w / 2) ^ 4) 2 0
    convert h using 1
    norm_num
  · norm_num [claim]
  · norm_num [claim]

theorem perihelion : perihelionFactor metric.gamma metric.beta = 1 := by
  rw [ppn.gamma_eq, ppn.beta_eq]; norm_num [perihelionFactor, claim]

theorem deflection : deflectionFactor metric.gamma = 1 := by
  rw [ppn.gamma_eq]; norm_num [deflectionFactor, claim]

theorem areal_ppn : schwarzschildAreal.SatisfiesPPN claim := by
  refine StaticMetric.satisfiesPPN_of_hasDerivAt (A' := fun _ => -2) (a₂ := 0) (b₁ := 2) (c₁ := 0)
    (by simp [schwarzschildAreal]) (by simp [schwarzschildAreal]) (by simp [schwarzschildAreal])
    ?_ rfl ?_ ?_ ?_ ?_ ?_
  · exact Eventually.of_forall fun w => hasDerivAt_one_sub_two_mul w
  · exact hasDerivAt_const _ _
  · exact hasDerivAt_inv_one_sub_two_mul_zero
  · exact hasDerivAt_const _ _
  · norm_num [claim]
  · norm_num [claim]

theorem harmonic_ppn : schwarzschildHarmonic.SatisfiesPPN claim := by
  have hp : ∀ x : ℝ, HasDerivAt (fun w : ℝ => 1 + w) 1 x := fun x => by
    simpa using (hasDerivAt_id' x).const_add 1
  have hm : ∀ x : ℝ, HasDerivAt (fun w : ℝ => 1 - w) (-1) x := fun x => by
    simpa using (hasDerivAt_id' x).const_sub 1
  have hne : ∀ᶠ w in 𝓝 (0 : ℝ), 1 + w ≠ 0 :=
    (hp 0).continuousAt.eventually_ne (by norm_num)
  refine StaticMetric.satisfiesPPN_of_hasDerivAt
    (A' := fun w => -2 / (1 + w) ^ 2) (a₂ := 4) (b₁ := 2) (c₁ := 2)
    (by simp [schwarzschildHarmonic]) (by simp [schwarzschildHarmonic])
    (by simp [schwarzschildHarmonic]) ?_ (by norm_num) ?_ ?_ ?_ ?_ ?_
  · filter_upwards [hne] with w hw
    have h := (hm w).div (hp w) hw
    show HasDerivAt (fun w : ℝ => (1 - w) / (1 + w)) _ w
    convert h using 1
    field_simp
    ring
  · have h := (hasDerivAt_const (0 : ℝ) (-2 : ℝ)).div ((hp 0).pow 2) (by norm_num)
    convert h using 1
    norm_num
  · have h := (hp 0).div (hm 0) (by norm_num)
    show HasDerivAt (fun w : ℝ => (1 + w) / (1 - w)) 2 0
    convert h using 1
    norm_num
  · have h := (hp 0).pow 2
    show HasDerivAt (fun w : ℝ => (1 + w) ^ 2) 2 0
    convert h using 1
    norm_num
  · norm_num [claim]
  · norm_num [claim]

theorem isotropic_is_reparam_of_areal (u : ℝ) (h1 : u ≠ 2) (h2 : u ≠ -2) :
    (schwarzschildAreal.reparam fun u => (1 + u / 2) ^ 2).A u = metric.A u ∧
    (schwarzschildAreal.reparam fun u => (1 + u / 2) ^ 2).B u = metric.B u ∧
    (schwarzschildAreal.reparam fun u => (1 + u / 2) ^ 2).C u = metric.C u := by
  have hp : 1 + u / 2 ≠ 0 := by
    intro h; apply h2; linarith
  have hm : 1 - u / 2 ≠ 0 := by
    intro h; apply h1; linarith
  have hp' : 2 + u ≠ 0 := by intro h; apply h2; linarith
  have hm' : 2 - u ≠ 0 := by intro h; apply h1; linarith
  have hd : deriv (fun u : ℝ => (1 + u / 2) ^ 2) u = 1 + u / 2 := by
    have h : HasDerivAt (fun u : ℝ => (1 + u / 2) ^ 2) (1 + u / 2) u := by
      have h' := (hasDerivAt_den u).pow 2
      convert h' using 1
      simp only [Nat.add_one_sub_one, pow_one]
      ring
    exact h.deriv
  have hq : 1 - 2 * (u / (1 + u / 2) ^ 2) = (1 - u / 2) ^ 2 / (1 + u / 2) ^ 2 := by
    field_simp; ring
  simp only [StaticMetric.reparam, schwarzschildAreal, metric, hd]
  refine ⟨?_, ?_, ?_⟩
  · rw [hq, div_pow]
  · rw [hq]; field_simp; ring
  · ring

end Theories.Standard
