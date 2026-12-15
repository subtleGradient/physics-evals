import PhysicsEvals.StaticMetric
import PhysicsEvals.WeakField

/-!
# claude-medium: what the theory states

From `theories/claude-medium/README.md` and `medium.py`.

**River.**  With `N = 1` and `h` flat, Postulate 1 gives, for a radial inflow of
speed `v`, the line element `−c² dt² + (dr + v dt)² + r² dΩ²`.  The stationary
inflow onto a point mass has `v² = 2μ/r`.  The claim is that a change of time
coordinate makes this the diagonal line element with `A = 1 − v²/c²`,
`B = 1/(1 − v²/c²)`, `C = 1`, that is `A = 1 − 2w`, `B = 1/(1 − 2w)`.

**Capillary.**  Where ordinary matter alone would give `g_bar` the medium gives
`g`, by one of two constitutive laws:

* simple:   `μ(g/a₀) g = g_bar` with `μ(x) = x/(1 + x)`, solved by
  `g = (g_bar + √(g_bar² + 4 g_bar a₀))/2`;
* screened: `g = g_bar / (1 − exp(−√(g_bar/a₀)))`.
-/

namespace Theories.ClaudeMedium

open PhysicsEvals

/-! ## river -/

/-- The `(dt, dr)` part of the river line element, `−c² dt² + (dr + v dt)²`. -/
def riverForm (c v dt dr : ℝ) : ℝ := -(c ^ 2 * dt ^ 2) + (dr + v * dt) ^ 2

/-- The `(dT, dr)` part of a diagonal line element, `−A c² dT² + B dr²`. -/
def diagonalForm (c A B dT dr : ℝ) : ℝ := -(A * c ^ 2 * dT ^ 2) + B * dr ^ 2

/-- The differential of the static time `T = t − ∫ v dr / (c² − v²)`. -/
noncomputable def staticTime (c v dt dr : ℝ) : ℝ := dt - v * dr / (c ^ 2 - v ^ 2)

/-- The static line element of a point mass: `A = 1 − 2w`, `B = 1/(1 − 2w)`, `C = 1`. -/
noncomputable def metric : StaticMetric where
  A := fun w => 1 - 2 * w
  B := fun w => 1 / (1 - 2 * w)
  C := fun _ => 1

def metricQ : RatMetric where
  A := fun w => 1 - 2 * w
  B := fun w => 1 / (1 - 2 * w)
  C := fun _ => 1

/-- `γ = β = 1` (returned by `gravity.ppn` for the elastic law; read off the
static line element by the harness for the others). -/
def claim : PPNClaim := { gamma := 1, beta := 1 }

/-! ## capillary -/

/-- The simple crossover function `μ(x) = x/(1 + x)`. -/
noncomputable def simpleMu (x : ℝ) : ℝ := x / (1 + x)

/-- `medium.capillary_response(g_bar, a0, "simple")`. -/
noncomputable def simpleG (a₀ gbar : ℝ) : ℝ := (gbar + Real.sqrt (gbar ^ 2 + 4 * gbar * a₀)) / 2

/-- The simple law as a response function: `ν(y) = (1 + √(1 + 4/y))/2`. -/
noncomputable def simpleNu (y : ℝ) : ℝ := (1 + Real.sqrt (1 + 4 / y)) / 2

/-- `medium.capillary_response(g_bar, a0, "screened")`. -/
noncomputable def screenedG (a₀ gbar : ℝ) : ℝ := gbar / (1 - Real.exp (-Real.sqrt (gbar / a₀)))

/-- The screened law as a response function: `ν(y) = 1/(1 − exp(−√y))`. -/
noncomputable def screenedNu (y : ℝ) : ℝ := 1 / (1 - Real.exp (-Real.sqrt y))

end Theories.ClaudeMedium
