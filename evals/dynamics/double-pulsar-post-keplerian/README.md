# dynamics/double-pulsar-post-keplerian

**Question.** PSR J0737−3039 is the one binary in which both neutron stars
were timed as pulsars. The two projected orbits give the mass ratio, the
Shapiro delay gives the inclination, and Kepler's third law then gives both
masses (1.3378 and 1.2487 solar masses) with no relativistic effect involved.
From that Keplerian description alone: how fast does the periastron advance,
how large is the Einstein delay, how large is the Shapiro range?

**Why it is in the suite.** The usual binary-pulsar tests hand a theory two
relativistic parameters and ask for a third. A theory whose relations cannot be
inverted for the measured values (scalar gravity, whose periastron retreats;
Newtonian gravity, which has no periastron advance) then has no answer and
escapes by abstaining. Here nothing has to be inverted. The price is precision:
the mass ratio is known to 1×10⁻³, so the three tests are at the 10⁻³ level
instead of 10⁻⁵.

**Data** (Kramer et al. 2021, Table IV; typed in `data/gravity-tests/binary_pulsars.yaml`):

| case | measured | general relativity from the Kepler masses | error used (inputs + measurement) |
|---|---|---|---|
| periastron advance | 16.899323(13) deg/yr | 16.8970 | 0.018 deg/yr |
| Einstein delay γ | 0.384045(94) ms | 0.38397 | 0.00017 ms |
| Shapiro range r | 6.162(21) μs | 6.1503 | 0.022 μs |

**Errors.** Each target's error is its published error plus the errors of the
five inputs carried through the first-order formulas of general relativity
(`../_shared.py`, `kepler_masses`, `propagated_sigma`). The mass ratio
dominates the first two. The three cases share that error and are scored as
independent.

**Check of the typed numbers.** `kepler_masses` gives m_A = 1.33783,
m_B = 1.24868; the paper quotes 1.3379(29) and 1.2487(14) for the masses from s
and R (p.22). In the unit tests.

**Scores** (full table in [../README.md](../README.md)). General relativity: 16.897°/yr (−0.13 σ),
0.38397 ms (−0.44 σ), 6.150 μs (−0.53 σ), PASS. Nordström: −2.816°/yr (1,100 σ), the same Einstein delay
(passes that case), no Shapiro delay (280 σ). Newton: 0, 0 and a range of −3.08 μs from corpuscular light;
fails all three.

**Known weaknesses.**

- "sin i" is the Shapiro shape parameter: a theory that has no Shapiro delay
  is given an inclination that was measured with one. The eclipse modelling
  (89.3° ± 0.1°) agrees with it; scintillation (88.1° ± 0.5°) is in tension and
  would raise the masses by 0.15%, the predicted advance by 0.1% (0.9 σ here).
- The mass ratio rests on pulsar B, which has been invisible since 2008.
- One system; the three numbers are not independent evidence.
- At this precision the test cannot see second-order effects. It is a test of
  kind (advance or retreat, delay or none), not of the fifth digit.
