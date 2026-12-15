import Theories.Nordstrom.Defs
import PhysicsEvals.Calculus

/-!
# nordstrom: proofs (untrusted; checked against `Challenge.lean` by comparator)
-/

namespace Theories.Nordstrom

open PhysicsEvals Filter Topology

theorem computed : metric.ComputedBy metricQ := by
  intro w
  simp [metric, metricQ]

theorem ppn : metric.SatisfiesPPN claim := by
  refine StaticMetric.satisfiesPPN_of_hasDerivAt (A' := fun w => -(2 * (1 - w))) (a₂ := 2)
    (b₁ := -2) (c₁ := -2)
    (by simp [metric]) (by simp [metric]) (by simp [metric]) ?_ (by norm_num) ?_ ?_ ?_ ?_ ?_
  · exact Eventually.of_forall fun w => hasDerivAt_one_sub_sq w
  · have h := ((hasDerivAt_one_sub_mul 1 (0 : ℝ)).const_mul 2).neg
    convert h using 1
    · ext w; simp
    · norm_num
  · show HasDerivAt (fun w : ℝ => (1 - w) ^ 2) (-2) 0
    simpa using hasDerivAt_one_sub_sq 0
  · show HasDerivAt (fun w : ℝ => (1 - w) ^ 2) (-2) 0
    simpa using hasDerivAt_one_sub_sq 0
  · norm_num [claim]
  · norm_num [claim]

theorem perihelion : perihelionFactor metric.gamma metric.beta = -1 / 6 := by
  rw [ppn.gamma_eq, ppn.beta_eq]; norm_num [perihelionFactor, claim]

theorem deflection : deflectionFactor metric.gamma = 0 := by
  rw [ppn.gamma_eq]; norm_num [deflectionFactor, claim]

end Theories.Nordstrom
