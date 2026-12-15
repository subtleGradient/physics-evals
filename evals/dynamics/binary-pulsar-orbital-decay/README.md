# dynamics/binary-pulsar-orbital-decay

**Question.** Two neutron stars in a tight orbit, one of them a pulsar. Given
what pulse timing says about the orbit, at what rate does the orbital period
change because of gravity? The theory is told timing observables only: period,
eccentricity, projected semi-major axis, the rate of periastron advance and one
more relativistic parameter. It is not told the masses. It has to get them
itself, with its own relations, and then say how much energy the orbit loses.

**Why it is in the suite.** This is the measurement that showed gravity
radiates. A theory with instantaneous action predicts zero. A theory whose
gravitational waves are of a different kind (scalar, dipole, a medium with
several wave speeds) predicts a different rate. The double pulsar measures the
rate to 6 parts in 100,000.

**Data.** Two systems (numbers typed in `data/gravity-tests/binary_pulsars.yaml`
and `data/dynamics-tests/binary_pulsars_extra.yaml`, with pages):

| | PSR B1913+16 (Weisberg & Huang 2016) | PSR J0737−3039A (Kramer et al. 2021) |
|---|---|---|
| P_b (d) | 0.322997448918(3) | 0.1022515592973(10) |
| e | 0.6171340(4) | 0.087777023(61) |
| x (s) | 2.341776(2) | 1.415028603(92) |
| periastron advance (deg/yr) | 4.226585(4) | 16.899323(13) |
| second parameter | γ = 4.307(4) ms | s = 0.999936(+9/−10) |
| also offered | | R = m_A/m_B = 1.0714(11) |
| observed dP_b/dt | −2.423(1)×10⁻¹² | −1.247920(78)×10⁻¹² |
| kinematic correction (Shklovskii + Galactic) | −0.025(4)×10⁻¹² | −1.68(11)×10⁻¹⁶ |
| mass-loss correction | | +2.9(2)×10⁻¹⁷ |
| **target** | **−2.398(4)×10⁻¹²** | **−1.247782(79)×10⁻¹²** |

**The kinematic correction is an input from astrometry, not from gravity.**
A source that accelerates along or across the line of sight changes its
apparent period. The authors subtract (i) the Shklovskii term, P_b μ² d / c,
from the proper motion μ and the distance d, and (ii) the difference between
the Galactic accelerations of the pulsar and of the Sun projected on the line of
sight, from a model of the Galaxy's rotation curve and disc. For B1913+16 the
correction is 1% of the effect and its error (the distance) *is* the error of
the test. For the double pulsar it is 10⁻⁴ of the effect and seven times
smaller than the timing error. The Galactic model is Newtonian dynamics with
a dark halo; a theory with a different Galactic field would shift the targets
by a fraction of the correction (see `theory_laden`).

**Errors.** Published error of the target, plus the errors of the inputs
carried through general relativity's own relations
(`../_shared.py`, `propagated_sigma`): 5.6×10⁻¹⁷ for B1913+16 (all from γ),
2.5×10⁻¹⁸ for J0737. Both are negligible next to the measurement. A theory
that gets its masses from R instead of the periastron advance inherits a
3×10⁻³ uncertainty that the eval does not add for it; it should return it as
its own sigma.

**Check of the typed numbers.** The general-relativistic formulas in
`_shared.py`, fed with the typed inputs, give −2.40263×10⁻¹² for B1913+16
(the paper: −2.40263(5)×10⁻¹²) and, with the paper's masses, −1.247810×10⁻¹²
for J0737 (the paper: −1.247810(+6/−7)×10⁻¹² at leading order). These are in
the unit tests.

**Scores** (full table in [../README.md](../README.md)). General relativity at leading order:
−2.40263×10⁻¹² (−1.2 σ) and −1.247801×10⁻¹² (−0.24 σ), PASS, with its own truncation stated as 1.7×10⁻¹⁶ and
1.1×10⁻¹⁶. Newton: 0 and 0, FAIL (600 σ and 16,000 σ). Nordström: −2.08×10⁻¹³ for the double pulsar
(13,000 σ), no answer for B1913+16. Einstein-aether: the general-relativistic value with an uncertainty
of the size of its couplings (the correction is not printed in a source on this machine). Brans–Dicke and
the asymmetric-tensor manuscripts abstain, for different reasons given in their fragments.

**Known weaknesses.**

- Two data points.
- A theory whose relation between periastron advance and mass has no solution
  for the measured advance (Nordström's scalar theory: the periastron
  retreats) cannot answer the B1913+16 case at all and is recorded as
  abstaining there, which understates its failure; the companion eval
  `dynamics/double-pulsar-post-keplerian` asks it the advance directly.
- The sixth digit of the double-pulsar test depends on corrections (second
  post-Newtonian periastron advance, spin-orbit coupling through the pulsar's
  moment of inertia, the next order of radiation reaction, mass loss) of which
  only the last was removed from the target. The status-quo module works at
  leading order and states the rest as its uncertainty.
