# gravity/solar-light-deflection

**Question.** A static observer at a given distance from a spherical mass sees a very distant source
at a given angle from the centre of the mass. By what angle is the apparent direction shifted away
from the mass, compared with where the source would be seen if the mass were not there?

    deflection_arcsec

**Why it is here.** Bending of light is where space curvature first shows. A theory that has only the
Newtonian potential in its time-time component (Newton's corpuscles, Einstein's 1911 calculation, any
"refractive index" built from the redshift alone) gets half. A conformally flat theory gets nothing.
The measurement is good to a part in 10⁴.

## Data

Radio interferometry measures group delays between antennas; the deflection enters as a change of the
apparent positions of quasars through the year. Two independent experiments, as quoted in Will's review
(arXiv:1403.7377, p.41):

| case | experiment | published | asked at | target |
|---|---|---|---|---|
| `vlbi-global-2009` | all geodetic VLBI sessions through 2008 | γ − 1 = (−1.6 ± 1.5) × 10⁻⁴ | 90° from the Sun, from 1 au | 4.07160 ± 0.00031 mas |
| `vlba-2005-limb` | VLBA, 3C279 and three nearby sources | γ − 1 = (−2 ± 3) × 10⁻⁴ | the limb, 0.2665° | 1.75101 ± 0.00026″ |

**These are not measured angles.** Each analysis fits one number, the coefficient (1+γ)/2 of the
first-order formula

    δ = (1+γ) · GM/(c²R) · (1 + cos ψ)/sin ψ        (Will's Eq. 59 with d = R sin ψ)

to delays from many sources over many sessions. The target is that formula times the fitted coefficient,
at one geometry per experiment. The geometries are ours: 90° for the all-sky survey ("at 90° from the
Sun, the deflection is still 4 milliarcseconds"), and the limb for the VLBA experiment because that is
how such results are conventionally quoted; the actual sources were a few degrees from the Sun. A theory
whose deflection depends on elongation differently from (1 + cos ψ)/sin ψ is therefore tested at two
angles, not against the data. Six other geometries (other masses, distances and angles) are asked and
not scored.

The solar radius enters only through the angle of the limb. For the IAU nominal radius the first-order
limb deflection is 1.7512″; Will prints 1.7505″ for his.

One direct measurement of an angle exists on this machine and is not scored because it is too weak to
add anything: Gravity Probe B saw its guide star move by 21 ± 7 mas when the Sun passed 22.1° from it
(arXiv:1105.3456, p.5; the paper quotes a prediction of 21.7 mas, the formula above gives 20.8 mas for
that angle at 1 au).

## Scores (2026-12-15)

| theory | 90° (mas) | limb (″) | verdict | why |
|---|---|---|---|---|
| newton | 2.0360 | 0.87559 | FAIL | a corpuscle falling past the Sun: exactly the "1/2" |
| nordstrom | 0 | 0 | FAIL | conformally flat: light does not bend |
| asymmetric-tensor-isotropic | 4.07193 | 1.75120 | PASS | γ = 1 follows from g_tt g_rr = −1 at first order |
| asymmetric-tensor | 4.07193 | 1.75119 | PASS | the printed line element is Schwarzschild; the manuscripts also print the full deflection formula |
| status-quo | 4.07193 | 1.75119 | PASS (χ²/dof 0.82) | Schwarzschild null geodesic |

The three metric theories differ in the sixth digit at the limb (second-order terms); the data stop at
the fourth. This eval does not separate the two forms of the Asymmetric Tensor metric (the line element of the
main extraction and the Cartesian matrix of the variant); the perihelion and the shadow do.

## Scoring

The two cases differ by a factor 430, so the prior is logarithmic (10⁻⁵ to 100″) and residuals are taken
in log₁₀. Near the measurement that equals a linear comparison. An answer of zero or of the wrong sign
sits at the bottom of the scale: it fails by a number of sigmas that has no meaning beyond "fails".

## Known weaknesses

- The central values are general relativity's formula times a fitted multiplier consistent with 1; see
  `theory_laden`. The eval can show other theories wrong, not general relativity.
- The numbers are taken from a review, not from the original analyses (Lambert & Le Poncin-Lafitte 2009;
  Fomalont et al. 2009), which are not on this machine. The elongations of the VLBA sources and the
  weighting of the global solution over the sky are therefore not known here.
- The observer is static and the Sun is a non-rotating point mass.
