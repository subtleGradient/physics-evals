# dynamics/g-dot

**Question.** At what fractional rate per year is the locally measured
gravitational constant changing today?

**Why it is in the suite.** If the strength of gravity is set by the state of
a cosmic medium or field (Dirac's large numbers, Brans–Dicke's scalar, any
"gravity from the rest of the universe" idea), the natural rate of change is
the expansion rate, 7×10⁻¹¹ per year. Orbits in the solar system have been
tracked well enough to see a rate ten thousand times smaller.

**Data.** Two independent techniques:

| case | what was tracked | Ġ/G (per year) | source |
|---|---|---|---|
| lunar-laser-ranging-2021 | Earth–Moon distance, 50 years | (−5.0 ± 9.6)×10⁻¹⁵ | Biskupek, Müller & Torre, arXiv:2012.12032, Table 1 |
| mars-ephemeris | ranging to Mars orbiters 1998–2008 | (0.1 ± 1.6)×10⁻¹³ | Will, arXiv:1403.7377, Table 5 (his ref. [202]) |

The errors are 1.3×10⁻⁴ and 2×10⁻³ of the Hubble rate.

**What a theory is told.** Which orbit, and the Hubble constant (73 km/s/Mpc
as quoted by Will on the same page), so that a theory whose drift is a fixed
multiple of the expansion rate responds to an input.

**Scores** (full table in [../README.md](../README.md)). General relativity, Newton, Nordström,
Einstein-aether: zero, PASS (+0.5 σ and −0.1 σ). Brans–Dicke at ω = 5: −1.24×10⁻¹¹ per year, FAIL
(1,300 σ against the lunar result, 78 σ against Mars). The asymmetric-tensor manuscripts are silent: abstains.

**Known weaknesses.**

- The Mars number bounds the Sun's GM. The Sun loses 0.9×10⁻¹³ of its mass per
  year; whether that was removed is not stated in the review, and it is more
  than half the error.
- The lunar result holds the rotation of the Moon's core fixed because it is
  70% correlated with Ġ; the same group's previous analysis gave a
  central value fourteen times larger with an error eight times larger.
- Both fits change G inside a general-relativistic model and nothing else. A
  theory in which masses or clock rates drift with G has to work out what an
  orbit would actually show.
- Zero is the cheapest answer and there is no handle: general relativity is
  flagged `insensitive`, which is accurate.
- Bounds over cosmic time (helioseismology, nucleosynthesis) and from pulsars
  are quoted in `eval.yaml` and not scored, because each assumes a model of
  G(t) or of neutron stars.
