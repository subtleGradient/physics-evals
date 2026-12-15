# galaxies/sparc-outer-from-inner

**Question.** Given the visible matter of a disk galaxy *and* the measured
rotation speeds of the inner half of its rotation curve, how fast does matter
orbit in the outer half?

**Why it is in the suite.** `galaxies/sparc-rotation-curves` gives a theory no
data, so a theory that needs numbers per galaxy (a dark halo, a mass-to-light
ratio, a distance) cannot show what it can do. Here it can: the inner half is
offered as calibration data, and the harness *measures* how many numbers were
fitted to it (generalized degrees of freedom, GDF) instead of taking the
theory's word. The scoreboard then shows accuracy and cost side by side.

**Data.** The same SPARC selection and inputs as `galaxies/sparc-rotation-curves`,
restricted to the 113 galaxies with at least 8 selected points. The inner half
is the first ⌈n/2⌉ radii (1,295 calibration points in all); the outer half is
scored (1,247 points).

**Scoring.** Residuals in log10 of the speed, with the covariance of the outer
points *conditioned on the inner points* under the five-mode error model of the
sister eval:

    C(outer | inner) = C_oo − C_oi C_ii⁻¹ C_io

Reason: inclination, distance and mass-to-light errors are common to both
halves. A theory that has matched the inner half has absorbed them as far as
the inner points determine them, and what remains uncertain about the outer
half is the conditional covariance, not the marginal one. With the marginal
covariance a fit that extrapolates 10% too high in every galaxy would be
excused by a distance error that the inner half has already excluded.

Consequence, stated plainly: **a theory that ignores the calibration data is
judged more strictly here than in the sister eval.** That is intended. A
zero-parameter theory shows its zero-parameter quality there; here every theory
is expected to settle the galaxy's own nuisance numbers on the inner half, and
pays 10 bits per measured degree of freedom in the net-bits column.

Verdict band: PASS χ²/dof ≤ 2, TENSION ≤ 4, FAIL beyond.

## The GDF probe on this eval (first use)

The harness asks a theory to predict the calibration points themselves, perturbs
the calibration targets by their errors, and estimates trace(∂prediction/∂data).
Measured here with three reference behaviours
([../tests/test_gdf.py](../tests/test_gdf.py), [theories/_spline](../../../theories/_spline)):

| behaviour | expected | measured GDF per galaxy |
|---|---|---|
| ignores the data (visible-matter Newton, asymmetric-tensor) | 0 | 0.00 |
| one mass-to-light scale with a 0.1 dex prior (mond) | ≤ 1 | 0.6–0.7 |
| halo mass, concentration and mass-to-light scale with priors (status-quo) | ≤ 3 | 1.3 |
| unregularised two-parameter halo fit (test fixture) | 2 | 1.7–1.8 |
| interpolation through the inner points (`_spline`) | points per galaxy | 7.62 of 7.6 (flag `interpolates-calibration`) |

Priors shrink the count, as they should: a number that the prior mostly fixes
is mostly not fitted. The unregularised fit comes out below 2 because some fits
end on a bound of the halo parameters. Per-galaxy estimates are noisy (a
two-parameter fit gives values from 0 to 3.5 with 8 repeats); the mean over
8 galaxies × 4 repeats has a standard error of about 0.3.

## Known weaknesses

- The conditional covariance inherits every weakness of the five-mode error
  model (Newtonian response, linearised inclination).
- "Inner half" is defined by point count. In galaxies with dense Hα data inside
  and sparse HI outside, the split radius is small in units of the disk scale
  length; in HI-only dwarfs it is large.
- Extrapolation rewards theories whose outer curve is fixed by the baryons (flat
  by construction) as much as theories that are right for the right reason. The
  sister eval and the lensing eval, which reaches 100 times further out, are the
  checks on that.
- A theory could answer the scored question from the calibration targets alone
  (for instance "the last inner speed, repeated"). That is legitimate
  extrapolation, it is measured by the GDF probe (≈ 1), and it scores well
  because rotation curves are flat: the eval does not by itself prove a
  mechanism.
