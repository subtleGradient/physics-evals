# nuclear/np-total-cross-section

**Question.** A neutron of laboratory kinetic energy T (1 to 350 MeV) hits a proton
at rest. What is the total cross section?

**Why this eval.** It is the simplest dynamical fact about the force between two
nucleons. At 1 MeV the cross section is 4.3 b, twenty times the geometric size of
a nucleon; by 350 MeV it has fallen to 34 mb. A classical picture of two small
drops has no way to produce that. Two numbers per spin state (a scattering length
and an effective range) reproduce it below about 20 MeV; above, the range and
spin structure of the force show.

**What the data are — read this first.** The source collection
(`data/buqeye-nn/`, from the BUQEYE box) contains **no measurements**. It has six
tables of *np* observables (there is no pp table and no phase shifts), each the
output of a Nijmegen analysis:

| group | what it is | used here |
|---|---|---|
| PWA93 | energy-dependent partial-wave analysis fitted to the np + pp database below 350 MeV: a summary of data | **targets** |
| Nijm I, Nijm II, Reid93 | potential models fitted to the same database as PWA93 | error model only |
| Nijm93, ESC96 | potential models with fewer parameters; differ from the four above by up to 6% | not used |

Of the seven observables in the collection (σ_tot, dσ/dΩ, analysing power, D, A,
A_xx, A_yy) only the total cross section is used. It is the one that is measured
directly and precisely (beam attenuation) over the whole energy range, so that the
partial-wave analysis has least freedom in it; the differential and spin
observables are interpolated by the analysis over angles and energies where
data are sparse or disagree, and an eval built on them would mostly test agreement
with the Nijmegen parametrisation. That judgement is ours; the raw database is not
on this machine to check it.

**Cases.** 24 energies, roughly evenly spaced in log T, fixed before any theory was
run; one case per energy so that a theory valid only at low energy can answer those
and abstain above (it is then scored as partial).

**Error model (ours, indicative).** σ = sqrt[(0.5% × value)² + d²], d = largest
difference between PWA93 and Nijm I / Nijm II / Reid93 at that energy. The result is
0.5% below 60 MeV rising to 1.1% at 350 MeV. The 0.5% floor is a choice standing
for what the four analyses share (one database, its normalisation errors). Because
the error model is invented, the verdict is a band: PASS χ²/dof ≤ 2, TENSION ≤ 4.

**Probes.** Jitter on `t_lab_mev` (the input is continuous).

**Known weaknesses.**

- Targets are model output standing in for data; see `theory_laden` for what the
  model assumed. A theory that disputes partial-wave quantum scattering can still
  be compared (the total cross section is operationally defined) but should treat
  the numbers above 30 MeV, where inelasticity is absent but many partial waves
  contribute, with that caveat.
- The 24 points are not independent: about 40 fit parameters generate the curve.
- The error floor is invented. With it, a four-parameter effective-range fit has
  χ²/dof far below 1 on the points it answers; that says the floor is generous at
  low energy, not that the theory is exact.
- Neutron–proton only. pp scattering (with the Coulomb interaction) and the
  spin observables would make a sharper eval and need the phase shifts or the
  database itself (Nijmegen NN-OnLine, SAID, or the Granada 2013 database).

**What the theories score (2026-12-15).**

| theory | verdict | closeness | χ²/dof | answered |
|---|---|---|---|---|
| `status-quo` (effective range, 4 fitted numbers, valid to 20 MeV) | PASS | 47% (100% on the 11 it answers) | 0.006 | 11 of 24 |
| `nn-spin-independent` (Wigner 1933: deuteron binding energy only) | FAIL | 42% (31% on the same 11) | 3417 | 24 of 24 |
| `liquid-drop`, `asymmetric-tensor`, `newton` | ABSTAIN | | | |

The famous wrong theory fails by a factor of two where the accepted one passes. Note
what the table also shows: above 20 MeV the accepted theory as implemented here says
nothing, and over the whole range the two closeness values are close, because a
one-number formula that is within 35% everywhere reproduces many bits of a quantity
that spans two decades. The verdict and the common-subset closeness rank them; the
overall closeness alone would not.

**Selftest (2026-12-15).** noise FAIL (closeness −2%, χ²/dof 4 × 10⁵); oracle PASS at
100% and flagged lookup-like; mutation detected.
