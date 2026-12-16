# dynamics/pulsar-white-dwarf-orbital-decay

**Question.** A neutron star and a white dwarf of known masses circle each other with a known period.
At what rate does the period change because of gravity alone?

**Why.** The two bodies are unlike: a neutron star is bound by gravity to about 0.2 of its mass, a
white dwarf to 10⁻⁴. In general relativity that makes no difference, because the gravitational mass
of a body does not depend on how it is bound (the strong equivalence principle), and the orbit decays
by quadrupole radiation alone. In most other theories of gravity the unlike pair has a varying
*dipole* moment and radiates far more strongly (Will, arXiv:1403.7377, Sec. 6.3). The double-neutron-star
eval [dynamics/binary-pulsar-orbital-decay](../binary-pulsar-orbital-decay/README.md) cannot see this:
there the two bodies are alike and the dipole nearly cancels. This eval is that missing test. It also
asks the question differently: the masses here do not come from relativistic timing but from the
optical spectrum of the white dwarf.

## Data

Table 1 of Gupta et al., arXiv:2104.04596 (a compilation; data file
[data/pulsar-white-dwarf/binaries.yaml](../../../data/pulsar-white-dwarf/binaries.yaml)):

| pulsar | m_pulsar (M☉) | m_companion (M☉) | P_b (d) | dP_b/dt measured | scored σ (with mass errors) | quadrupole formula |
|---|---|---|---|---|---|---|
| J1738+0333 | 1.46 (+0.06 −0.05) | 0.181 (+0.008 −0.007) | 0.3547907398724 | (−25.9 ± 3.2) × 10⁻¹⁵ | 3.5 × 10⁻¹⁵ | −27.5 × 10⁻¹⁵ |
| J0348+0432 | 2.01 ± 0.04 | 0.172 ± 0.003 | 0.102424062722 | (−0.273 ± 0.045) × 10⁻¹² | 0.045 × 10⁻¹² | −0.259 × 10⁻¹² |
| J1012+5307 | 1.64 ± 0.22 | 0.16 ± 0.02 | 0.60467272355 | (−1.5 ± 1.5) × 10⁻¹⁴ | 1.5 × 10⁻¹⁴ | −1.09 × 10⁻¹⁴ |

The fourth row of the table, the double pulsar J0737−3039, is typed and not scored: it is a pair of
neutron stars and is already counted, with a later and far more precise measurement, by the other eval.

**Error model (stated before any theory was run).** Published 1σ errors. The uncertainty of the
input masses is moved to the data side with the response of the quadrupole formula, masses treated
as independent; it is the smaller part in every case. Verdict by p-value (PASS above 0.0027).

## What is theory-laden

See `theory_laden` in [eval.yaml](eval.yaml). The two that matter most:

1. **Secondary source.** The table calls the decay "the observed value". For J1738+0333 another file
   on this machine (Will 2014, p.71) says the same number is the *intrinsic* decay after the kinematic
   correction. For the other two no file here says so; from memory they are intrinsic values too. The
   original timing papers are on the wish list.
2. **Masses from white-dwarf physics.** A spectrum, model atmospheres and a mass–radius relation give
   the companion mass; the ratio of Doppler amplitudes gives the pulsar mass. No general-relativistic
   timing parameter enters, which is what makes the comparison a test; but the masses are only as good
   as the white-dwarf models.

## Who is favoured

General relativity (all three agree with the quadrupole formula; the source compiled them to bound
an alternative). `brans-dicke` and `newton` are named under `selected_for`: that they fail was
known when the eval was added, from the physics (a theory with dipole radiation at a coupling of order
one; a theory with no radiation) and not from a run. The order was: error model and eval committed
(0d8e269); then the two rows' modules written and run for the first time (1a42881). No number of
either row was computed before the error model was fixed, beyond an order-of-magnitude estimate of the
Brans–Dicke dipole term made while deciding whether the row could answer at all (about 10⁻¹¹ against a
measured 10⁻¹⁴). `einstein-aether` was not computed, before or after: its dipole term needs
the neutron star's sensitivity, for which Gupta et al. derive a closed-form expression (their Eq. 82,
Tolman VII equation of state) that was not implemented here; the row does not answer this eval yet.

## Known weaknesses

- Three systems, one of them (J1012+5307) measured to 100%: it only rules out radiation several times
  stronger than the quadrupole formula.
- A theory close to general relativity is not separated from it: the best case is 12% (J1738+0333).
- No holdout.
- A theory with dipole radiation needs the neutron star's sensitivity, which depends on the equation
  of state; the eval gives only "neutron star" and "white dwarf".
