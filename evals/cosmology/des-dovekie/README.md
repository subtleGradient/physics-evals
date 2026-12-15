# cosmology/des-dovekie

**Question.** Given the redshift of a Type Ia supernova, how bright does it appear? The Dark Energy Survey
five-year sample after the collaboration's 2025 recalibration ("Dovekie"), every supernova, full covariance.

**Status: shown, not counted** (`counts: false`). The sharp form,
[cosmology/des-dovekie-nodes](../des-dovekie-nodes/README.md), counts.

**Data.** The Dovekie re-analysis of DES-SN5YR (Popovic et al. 2025, arXiv:2511.07517, with the photometric
calibration of arXiv:2506.05471): 1820 supernovae, 0.025 < z < 1.14 (197 from the external low-redshift
samples). Recipe as in the likelihood file shipped with the release (`DES-Dovekie-SN_Likelihood.py`): `MU`
against `zHD`, (1 + z_hel) in the luminosity distance, all rows, offset marginalised. The release gives
the *inverse* of the statistical + systematic covariance as an upper triangle; it is inverted once and
cached. **The paper itself is not on this machine**: everything said here about the analysis comes from the
release's README, its likelihood file and the original DES-SN5YR paper (Vincenzi et al. 2024).

**What the theory sees.** Two redshifts per supernova: `z_cmb`, the cosmological redshift (CMB frame,
corrected for peculiar motion), and `z_hel`, the heliocentric redshift as observed. It returns
`mu_mag` = 5 log10(d_L) plus any constant. It never sees a magnitude.

**Scoring.** χ² with the released covariance after profiling one additive constant; 1819 degrees of freedom.
Flat ΛCDM fitted to this eval gives Ω_m = 0.330 ± 0.015 (the same fit to the original calibration, in
cosmology/des-sn5yr, gives 0.352 ± 0.017); no published value is on this machine to compare with.

| theory | verdict | closeness | χ² / dof | Δχ² vs best | σ |
|---|---|---|---|---|---|
| status-quo | PASS | 96.7% | 1637.0 / 1819 | +0.0 | 0.0 |
| milne | PASS | 96.6% | 1664.8 / 1819 | +27.8 | 0.0 |
| asymmetric-tensor | PASS | 96.6% | 1662.4 / 1819 | +25.4 | 0.0 |
| eds | FAIL | 92.9% | 2558.8 / 1819 | +921.8 | 11.0 |
| tired-light | FAIL | 87.8% | 4202.5 / 1819 | +2565.4 | 29.4 |
| newton | FAIL | 88.4% | 4009.1 / 1819 | +2372.1 | 27.5 |

(2026-12-15.) The verdict cannot see a Δχ² of 25–28 on 1819 degrees of freedom; see the node eval.

**Known weaknesses.**

- `theory_laden` in [eval.yaml](eval.yaml); as for the original release, plus the fact that the description
  of the recalibration could not be checked against its paper here.
- The low-redshift anchor is shared with Pantheon+.

**Selftest (2026-12-15).** noise: FAIL, closeness 1%, χ²/dof ≈ 1.6 × 10³. oracle: PASS at 100%, flagged
`lookup-like`. Mutation: FAIL, χ²/dof 6.9.
