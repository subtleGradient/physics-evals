# particle/three-jet-rate-running

**What is asked.** Cluster the hadrons of an e⁺e⁻ annihilation into jets with the JADE algorithm
at resolution y_cut. Given the fraction of three-jet events at 34.6 GeV, what is it, at the same
y_cut, at 22, 30, 38 and 44 GeV (JADE) and at 91 GeV (OPAL)? The three-jet fraction is, to a
first approximation, proportional to the strength of the coupling between quarks and gluons at
that energy. If the coupling did not change, the fraction would not change.

**Why this and not α_s.** [particle/alpha-s-running](../alpha-s-running/) asks for a parameter of
QCD that only QCD has. This eval asks for a counted fraction of events, which any theory of
hadron production could predict. No data are shared with that eval (it uses charm decays, the τ
lifetime, a Z-pole fit, ALEPH event shapes of 1990 and ATLAS jet correlations).

**Data.** JADE 1988 (Phys. Lett. B 213, 235; HEPData ins263579, Table 2): three-jet fractions at
five energies and eight resolutions y_cut = 0.03 … 0.14. OPAL 1990 (Phys. Lett. B 235, 389;
ins283783, Table 1): the same at the Z. Sixteen cases: for each y_cut one with JADE's four other
energies, one with the Z. The reference, an input, is JADE's point at 34.6 GeV (the most
precise: ±0.2 to ±0.5 per cent of events).

**Error model (fixed before any theory was run through the harness).** Published errors; the
error of the reference enters every target of a case as a common term. The cases are **not**
independent (the same events reclassified at eight resolutions), so the verdict is a band in
χ² per point (PASS below 2), not a p-value. What the author had computed beforehand: the
lowest-order QCD and abelian ratios at y_cut = 0.08 by hand, to see that the question had
discriminating power; the error model was not changed afterwards (the status quo lands just
outside the band and is left there).

**Results (2026-12-15, first run).**

| theory | verdict | closeness | χ² / points | JADE 22–44 GeV | OPAL 91 GeV |
|---|---|---|---|---|---|
| status-quo (QCD, lowest order, one-loop running) | TENSION (χ²/point 2.04, band 2.0) | 92.5% | 81.4 / 40 | 74.8 / 32 | 6.6 / 8 |
| a coupling that does not change (not a row; computed for this table) | | | 551 / 40 | 315 / 32 | 237 / 8 |
| abelian-qcd (C_A = 0: the coupling grows) | FAIL | 38.8% | 22 488 / 35 | 2 799 / 32 | 19 689 / 3; declines 5 of 8 |
| scalar-gluon | out of scope (declines) | | | | |

At y_cut = 0.08:

| √s (GeV) | measured | QCD, lowest order | abelian |
|---|---|---|---|
| 22 | 0.271 ± 0.012 | 0.248 | 0.158 |
| 30 | 0.231 ± 0.015 | 0.228 | 0.196 |
| 34.6 | 0.220 ± 0.004 (input) | | |
| 38 | 0.227 ± 0.009 | 0.215 | 0.240 |
| 44 | 0.201 ± 0.005 | 0.208 | 0.278 |
| 91 | 0.175 ± 0.007 | 0.177 | (coupling diverges at about 60 GeV) |

**What is honest to claim.**

- The three-jet fraction falls with energy, by a fifth between 34.6 GeV and the Z. A constant
  coupling misses by χ² = 551 for 40 numbers; the abelian theory, whose coupling must grow,
  predicts a rise and is wrong at every energy.
- Lowest-order QCD carries the fraction from 34.6 GeV to the Z within the errors at all eight
  resolutions (χ² = 6.6 for 8). That step crosses two detectors and is the cleaner half of the
  test, because hadronization matters least at the two higher energies.
- Inside JADE's range QCD at this order is **not** a good fit: at 22 GeV the measured fractions
  are higher than predicted at every resolution (by 0.02 to 0.05, two to four standard
  deviations each), and the eval's verdict is TENSION. Hadronization, which raises the apparent
  three-jet rate at low energy, is the expected cause and is not computed here; the next order
  in the coupling is not computed either. The status quo's stated uncertainty (11.5% of the
  predicted change) covers neither; with it included χ² per point is 1.86, just inside the
  band. The verdict shown does not use it.
- The calculation fixes an *effective* coupling from the reference fraction (about 0.2 at
  34.6 GeV), not α_s: at this order the three-jet rate computed from α_s(M_Z) = 0.12 is 0.129 at
  y_cut = 0.08 where OPAL measure 0.175. The eval tests how the fraction changes, not how large it
  is.

**Who is favoured by this eval existing.** Theories whose coupling falls with energy, and
among them any that falls at QCD's rate. Hadronization also makes the rate fall with energy
(second entry of `theory_laden`), so a theory with a constant coupling and honest
hadronization would be treated unfairly by the 22 GeV points; none is on the board. The
author knew JADE's and OPAL's conclusions (`selected_for`).

**Known weaknesses.**

- Forty numbers, about five independent energies. The χ² per point is indicative.
- One reference energy. A different choice would move every prediction by the reference's own
  error; that is in the covariance, but the choice of the most precise point is the author's.
- Jets are taken for partons at all energies.
- The abelian row declines at the Z for five resolutions (its one-loop coupling has diverged);
  those cases do not enter its χ².
- The later reanalysis of JADE and OPAL data with one algorithm from 35 to 189 GeV
  (JADE and OPAL 2000, in Rivet's reference data under
  `13_pythia8318-rivet4.1.5-sources`) is not used: its 35 and 44 GeV points are the same JADE
  events, and one survey is counted once.

**Selftest (2026-12-15).** noise: FAIL, closeness −6%, χ²/dof 3.6 × 10³. oracle: PASS at 100%
and flagged `lookup-like`. Mutation detected (χ²/dof 10.8). Provenance verified (2 files).
