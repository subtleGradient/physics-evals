# atomic/hydrogen-fine-structure

**Question.** In hydrogen, two levels share n and l and differ in j. How far apart are they?
Nine intervals: 2p, 3p, 3d, 4p, 4d, 4f, 5p, 8d, 12d.

**Why this eval.** It isolates what spin and relativity add to the 1913 formula. Bohr's model has
no such splitting; the Dirac equation gives it to a part in a thousand; the remaining thousandth
is the electron's anomalous magnetic moment. Three theories, three distinct outcomes.

**Data.** Differences of the NIST ASD levels used by
[atomic/hydrogen-levels](../hydrogen-levels/README.md) wherever both members of a doublet are
flagged experimental. The best is 2p3/2 − 2p1/2 = 10 969.05(2) MHz; the worst, 4f, is known to 0.7%.

**Scoring.** χ² with the quadrature sum of the two level uncertainties; p-value verdict. Prior:
log-uniform from 10⁻⁵ to 10 cm⁻¹; zero or a wrong sign matches nothing.

**Not counted in totals** (`counts: false`): the intervals are differences of levels already
scored by atomic/hydrogen-levels.

**Results (2026-12-15, run here).**

| theory | verdict | closeness | χ²/dof | note |
|---|---|---|---|---|
| bohr | FAIL | −17.5% | 3.8 × 10¹⁴ | answers 0 |
| dirac | FAIL | 73.7% | 3.2 × 10⁵ | right to 1 × 10⁻³; misses the anomalous moment (1700σ on 2p) |
| status-quo | PASS | 98.2% | 1.23 | 10 969.051 MHz for 2p |
| asymmetric-tensor | ABSTAIN | | | no statement about intervals within a shell |
| newton | ABSTAIN | | | |

**Known weaknesses.**

- The quadrature sum of level uncertainties is exact only for independently determined levels;
  it holds for 2p and is unverified for the others.
- The intervals fall off as 1/n³ and the precise ones dominate χ²: this eval is mostly 2p, 4p
  and the two-photon d levels.
- Not independent of atomic/hydrogen-levels (hence not counted).

**Selftest (2026-12-15).** noise FAIL; oracle PASS at 100%, flagged lookup-like; mutation
detected; provenance verified.
