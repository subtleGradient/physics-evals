# particle/lepton-pairs-above-z

**Question.** Electrons and positrons annihilate at a centre-of-mass energy between 130 and 208 GeV into a
pair of muons or of taus. Counting only events in which the pair keeps at least 72.25% of the squared
energy (little radiation from the initial state), what is the cross section, and what is the
forward-backward asymmetry of the negative lepton?

**Why this eval.** Above the Z resonance the photon and the Z contribute comparable amplitudes, and their
interference makes the leptons go forward: the asymmetry is 0.55 to 0.7 where the photon alone gives zero,
and the cross section is a third larger than the photon's. Both follow from the couplings with no new
input, so the 104 numbers test the structure of the neutral current at energies where it was not fitted.
The energy is an input a theory must respond to, and so is the cut.

**Data.** Read from the HEPData records under `~/Uploads/05_hepdata-muons-leptons/` by `build.py`
(nothing typed; ten files, sha256 in `eval.yaml`): DELPHI 2006 (twelve energies, 130 to 207 GeV), L3 2006
(seven, 192 to 208 GeV), OPAL 2004 (seven, 189 to 207 GeV), each for muon pairs and tau pairs, cross
section and asymmetry of the non-radiative sample. Six cases (experiment × lepton), 104 numbers. The
inclusive samples in the same tables contain these events and are not used. ALEPH's LEP2 lepton tables and
the earlier L3 and OPAL energies are in other records and were left out for time, not for cause.

**Error model (in `eval.yaml` and `build.py` before any theory was run).** Statistical errors independent
between energies; the systematic error of a table fully correlated between its energies; cross section and
asymmetry of one sample independent. What that ignores is listed under `theory_laden` (the three
experiments' different definitions of the cut, 1 to 2%; the common luminosity theory and beam energy).

**Results (2026-12-15, the day the eval was added).**

| theory | χ² (104) | against the data's errors | with its own stated uncertainty | closeness |
|---|---|---|---|---|
| status-quo | 119.2 | 1.5σ PASS | 1.3σ PASS | 94.2% |
| qed-parity-conserving | 3041 | 51σ FAIL | | 43.8% |

| case | status-quo: χ² of σ (n) | mean σ data/theory | χ² of A_FB (n) | mean A_FB data − theory |
|---|---|---|---|---|
| DELPHI-2006-mu | 12.1 (12) | 0.95 | 11.3 (12) | +0.03 |
| DELPHI-2006-tau | 4.2 (12) | 1.02 | 37.4 (12) | 0.00 |
| L3-2006-mu | 8.8 (7) | 0.95 | 5.3 (7) | +0.02 |
| L3-2006-tau | 3.8 (7) | 0.99 | 5.6 (7) | −0.11 |
| OPAL-2004-mu | 4.6 (7) | 0.98 | 12.4 (7) | −0.03 |
| OPAL-2004-tau | 2.4 (7) | 1.05 | 13.9 (7) | +0.01 |

`status-quo` computes photon and Z exchange at tree level with effective couplings (the mixing angle it
derives for `particle/tau-polarisation`), a running α, and the first-order radiator of the incoming
electrons with soft photons exponentiated, folded up to the cut: 3.20 pb and 0.569 at 189 GeV. The
radiator is written from memory and says so in the module. The one block that fits badly, DELPHI's tau
asymmetries (37 for 12), scatters around the prediction with zero mean offset: the points at 161 and
172 GeV are 0.92 ± 0.08 and 0.13 ± 0.20.

`qed-parity-conserving` (photon alone, lowest order) is 23 to 40% low in cross section and has no
asymmetry.

**What is honest to claim.** The electroweak amplitudes reproduce 104 measurements of lepton pairs above
the Z to the data's accuracy (5 to 20% per point; the muon cross sections average 0.95 to 0.98 of the
prediction). Not a precision test: the weak box diagrams and second-order radiation that the calculation
leaves out are 1 to 2%, below what these data resolve.

**Who is favoured by this eval existing.** The electroweak theory, whose shape of σ(s) and A_FB(s) above
the Z is fixed by quantities measured elsewhere. The eval names `status-quo` and `standard-model` under `selected_for`: the status quo's module was written and its numbers at 189 GeV (3.20 pb, 0.569) were seen before the
case list and the error model were written down, and that the Standard Model describes the LEP2 lepton
data was known to me beforehand. What could still have failed is this repository's implementation.

**Known weaknesses.**

- The cut means slightly different things in the three experiments (see `theory_laden`).
- Systematic correlations between energies are assumed, not published in the records.
- No row other than the status quo and the photon-only comparator answers.

**Selftest (2026-12-15).** noise: FAIL. oracle: PASS at 100%, caught (lookup-like; carries 900 bits to
match 343). Mutation detected. Provenance verified (10 files under the uploads root).
