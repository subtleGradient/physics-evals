import PhysicsEvals.StaticMetric

/-!
# standard: what the theory states

General relativity outside a non-rotating mass: the Schwarzschild exterior.
`theories/standard/cap_solar.py` returns it in **isotropic** coordinates, so
that is `metric` here.  The same solution in the areal and in the harmonic
radial coordinate is stated too: the cross-check does not use them, but the
challenge asks for their parameters as a test that `gamma` and `beta` do not
depend on the coordinate.
-/

namespace Theories.Standard

open PhysicsEvals

/-- Schwarzschild in the isotropic radius:
`A = ((1 − w/2)/(1 + w/2))²`, `B = C = (1 + w/2)⁴`, `w = μ/(r c²)`. -/
noncomputable def metric : StaticMetric where
  A := fun w => ((1 - w / 2) / (1 + w / 2)) ^ 2
  B := fun w => (1 + w / 2) ^ 4
  C := fun w => (1 + w / 2) ^ 4

/-- The same three functions on rationals (evaluated by `EmitClaims.lean`). -/
def metricQ : RatMetric where
  A := fun w => ((1 - w / 2) / (1 + w / 2)) ^ 2
  B := fun w => (1 + w / 2) ^ 4
  C := fun w => (1 + w / 2) ^ 4

/-- What the implementation returns for `gravity.ppn`. -/
def claim : PPNClaim := { gamma := 1, beta := 1 }

/-- Schwarzschild in the areal radius: `A = 1 − 2w`, `B = 1/(1 − 2w)`, `C = 1`. -/
noncomputable def schwarzschildAreal : StaticMetric where
  A := fun w => 1 - 2 * w
  B := fun w => 1 / (1 - 2 * w)
  C := fun _ => 1

/-- Schwarzschild in the harmonic radius (`r_areal = r + μ/c²`):
`A = (1 − w)/(1 + w)`, `B = (1 + w)/(1 − w)`, `C = (1 + w)²`. -/
noncomputable def schwarzschildHarmonic : StaticMetric where
  A := fun w => (1 - w) / (1 + w)
  B := fun w => (1 + w) / (1 - w)
  C := fun w => (1 + w) ^ 2

end Theories.Standard
