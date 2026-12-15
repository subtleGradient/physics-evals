import PhysicsEvals.StaticMetric

/-!
# nordstrom: what the theory states

Nordström's second theory: `g = φ² η` with `φ = 1 − U` outside a point mass, so
the line element is `(1 − w)² (−c² dt² + dr² + r² dΩ²)`
(`theories/nordstrom/theory.js`).
-/

namespace Theories.Nordstrom

open PhysicsEvals

/-- `A = B = C = (1 − w)²`. -/
noncomputable def metric : StaticMetric where
  A := fun w => (1 - w) ^ 2
  B := fun w => (1 - w) ^ 2
  C := fun w => (1 - w) ^ 2

def metricQ : RatMetric where
  A := fun w => (1 - w) ^ 2
  B := fun w => (1 - w) ^ 2
  C := fun w => (1 - w) ^ 2

/-- What the implementation returns for `gravity.ppn`. -/
def claim : PPNClaim := { gamma := -1, beta := 1 / 2 }

end Theories.Nordstrom
