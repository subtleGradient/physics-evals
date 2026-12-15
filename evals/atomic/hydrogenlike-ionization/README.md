# atomic/hydrogenlike-ionization

> **The targets of this eval are calculations, not measurements.** It is shown on the scoreboard
> and not summed into any total (`counts: false`).

**Question.** A nucleus of charge Z = 1 … 6 (¹H, ⁴He, ⁷Li, ⁹Be, ¹¹B, ¹²C) holds one electron in its
ground level. How much energy removes it?

**Why keep it.** It tests the Z² scaling, the relativistic correction (∝ Z⁴) and the radiative
and nuclear-size corrections (∝ Z⁴ and beyond) over a factor of 1300 in their size, against the
best numbers available. What it cannot do is confront a theory with nature: NIST's recommended
ionization energies for all six species are QED calculations (flagged by parentheses in the
database; see [PROVENANCE.md](../../../data/nist-asd/PROVENANCE.md)). For hydrogen the value is tied
to experiment through the fitted Rydberg constant and proton radius; for the ions it is a
prediction of the same theory. Measured Lyman lines of these ions exist and agree with the
calculations at lower precision, but no such table is on this machine.

**Scoring.** χ² against the reference values with the uncertainties their authors state
(1 × 10⁻¹² to 2 × 10⁻⁹); a FAIL means "differs from the reference calculation at its claimed
accuracy". Prior: log-uniform, 1 eV to 10 keV.

**Results (2026-12-15, run here).**

| theory | verdict | closeness | χ²/dof | note |
|---|---|---|---|---|
| asymmetric-tensor | FAIL | 40.7% | 6.4 × 10¹⁶ | E_bind = m_e c²(1 − √(1 − (Zα)²)): the Dirac value for an infinitely heavy nucleus; dead to the nuclear mass |
| bohr | FAIL | 41.8% | 2.6 × 10¹³ | misses the Z⁴ term |
| dirac | FAIL | 49.8% | 1.4 × 10¹² | misses the Lamb shift |
| status-quo | FAIL | 76.2% | 3.0 × 10⁵ | 5 × 10⁻¹⁰ (H) to 5 × 10⁻⁷ (C⁵⁺) from the reference, as its omitted α(Zα)⁶ terms predict; stated PASS, vagueness 26% |
| newton | ABSTAIN | | | |

**Known weaknesses.**

- Circular for the status quo: its own best calculation is the target. The row above measures
  the truncation of this repository's implementation, nothing more.
- For He II to C VI the reading of the parentheses as "theoretical" is the database-wide
  convention; no note confirming it is shipped with the table.
- Nuclear masses of Li, Be, B, C are derived here from atomic masses (AME2020) and electron
  binding energies; radii of those four are from electron scattering and muonic atoms
  (Angeli & Marinova 2013). Both are inputs, not targets.

**What would make it a counted eval.** A table of measured transition wavelengths or frequencies
of He⁺ to C⁵⁺ (Lyman-α, or the He⁺ 1s–2s interval) with experimental errors.

**Selftest (2026-12-15).** noise FAIL; oracle PASS at 100%, flagged lookup-like; mutation
detected; provenance verified (6 sources).
