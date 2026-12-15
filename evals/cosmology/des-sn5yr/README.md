# cosmology/des-sn5yr

**Question.** Given the redshift of a Type Ia supernova, how bright does it appear? Every supernova of the
Dark Energy Survey five-year sample as first released, with the collaboration's covariance.

**Status: shown, not counted** (`counts: false`). The sharp form is
[cosmology/des-sn5yr-nodes](../des-sn5yr-nodes/README.md); the counted DES eval is the recalibrated
[cosmology/des-dovekie-nodes](../des-dovekie-nodes/README.md).

**Data.** DES-SN5YR release 1.3 (Vincenzi et al. 2024, arXiv:2401.02945): 1635 photometrically classified
supernovae from DES (0.06 < z < 1.12 in the table) and 194 spectroscopic ones at 0.025 < z < 0.093 from CfA,
CSP and Foundation; 1829 in all. The recipe is the release's own (its README and likelihood): distance moduli `MU`
against `zHD`, (1 + z_hel) in the luminosity distance, covariance = `STAT+SYS.txt.gz` (systematics only)
plus `MUERR_FINAL`² on the diagonal, the absolute offset marginalised. No further cut. Files are referenced
in the owner's uploads (16 MB compressed) and the matrix is cached under `.cache/cosmology/`.

**What the theory sees.** Two redshifts per supernova: `z_cmb`, the cosmological redshift (CMB frame,
corrected for peculiar motion), and `z_hel`, the heliocentric redshift as observed. It returns
`mu_mag` = 5 log10(d_L) plus any constant. It never sees a magnitude.

**Scoring.** χ² with that covariance after profiling one additive constant; 1828 degrees of freedom.
Flat ΛCDM fitted to this eval gives Ω_m = 0.352 ± 0.017. The collaboration's cosmology-results paper is not on
this machine, so this number is not checked against a published one here.

| theory | verdict | closeness | χ² / dof | Δχ² vs best | σ |
|---|---|---|---|---|---|
| status-quo | PASS | 96.7% | 1652.4 / 1828 | +0.0 | 0.0 |
| milne | PASS | 96.7% | 1665.1 / 1828 | +12.7 | 0.0 |
| asymmetric-tensor | PASS | 96.7% | 1668.4 / 1828 | +15.9 | 0.0 |
| eds | FAIL | 93.3% | 2395.0 / 1828 | +742.6 | 8.6 |
| tired-light | FAIL | 88.4% | 3796.6 / 1828 | +2144.2 | 25.2 |
| newton | FAIL | 88.9% | 3637.6 / 1828 | +1985.2 | 23.5 |

(2026-12-15.) As with Pantheon+, the error floor is tuned to χ²/dof = 1 and the verdict cannot see a
Δχ² of 13–16; see the node eval.

**Known weaknesses.**

- `theory_laden` in [eval.yaml](eval.yaml). Specific to DES: the sample is photometrically classified, and
  rows that the classifier thinks are probably not Type Ia have errors inflated up to hundreds of
  magnitudes. They stay in the vector and carry no weight.
- The 194 low-redshift supernovae are also in Pantheon+: the two compilations are not independent.
- The status-quo Ω_m = 0.295 was not fitted here; this eval is out of sample for it, and costs it
  Δχ² = 12.4 relative to this eval's own best Ω_m (0.352 ± 0.017).

**Selftest (2026-12-15).** noise: FAIL, closeness 0%, χ²/dof ≈ 1.5 × 10³. oracle: PASS at 100%, flagged
`lookup-like`. Mutation: FAIL, χ²/dof 6.9.
