import PhysicsEvals.StaticMetric
import Theories.Standard.Defs

/-!
# binyamin-at: what the theory states

The Asymmetric Metric-Tensor sources give two static line elements around a
point mass, both with `α_s² = 1 − 2GM/(r c²) = 1 − 2w`
(`theories/binyamin-at/cap_solar.py`; audit log of 2026-12-15, experiment E1):

* isotropic (Preprint Sec. 3.1, Lean `U_isotropic_diag`):
  `diag(−α_s², 1/α_s², 1/α_s², 1/α_s²)` in Cartesian coordinates, that is
  `B = C = 1/α_s²` in the radial–angular form used here;
* areal (Cheat Sheet "Rosetta" section): `diag(−α_s², 1/α_s², r², r² sin²θ)`.

Each is a variant of the theory; each carries its own claim.
-/

namespace Theories.BinyaminAT

open PhysicsEvals

/-- Variant `isotropic`: `A = 1 − 2w`, `B = C = 1/(1 − 2w)`. -/
noncomputable def isotropicMetric : StaticMetric where
  A := fun w => 1 - 2 * w
  B := fun w => 1 / (1 - 2 * w)
  C := fun w => 1 / (1 - 2 * w)

def isotropicMetricQ : RatMetric where
  A := fun w => 1 - 2 * w
  B := fun w => 1 / (1 - 2 * w)
  C := fun w => 1 / (1 - 2 * w)

/-- Variant `areal`: `A = 1 − 2w`, `B = 1/(1 − 2w)`, `C = 1`. -/
noncomputable def arealMetric : StaticMetric where
  A := fun w => 1 - 2 * w
  B := fun w => 1 / (1 - 2 * w)
  C := fun _ => 1

def arealMetricQ : RatMetric where
  A := fun w => 1 - 2 * w
  B := fun w => 1 / (1 - 2 * w)
  C := fun _ => 1

def isotropicClaim : PPNClaim := { gamma := 1, beta := 0 }

def arealClaim : PPNClaim := { gamma := 1, beta := 1 }

end Theories.BinyaminAT
