# cosmology/union3-nodes

**Question.** How does the apparent brightness of Type Ia supernovae change with redshift between z = 0.05
and 2.26? Union3 as its authors publish it: 22 distance moduli with a covariance.

**Status: shown, not counted** (`counts: false`). About 97% of the Pantheon+ supernovae were also considered
for Union3 (Rubin et al. 2023, caption of Fig. 26), and Pantheon+ is counted. Union3 is kept because the
analysis is independent in method: a Bayesian hierarchical model (UNITY1.5) instead of the BBC pipeline
shared by Pantheon+ and DES, with noticeably more conservative errors.

**Data.** Rubin et al. 2023 (arXiv:2311.12098), Sec. 5.1: 2087 supernovae compressed by the authors to
"spline-interpolated distance moduli" at 22 nodes (steps of 0.05 to z = 0.8, then wider) with their posterior
covariance. Vendored in `data/union3/`. Literature check: flat ΛCDM fitted to this eval gives Ω_m = 0.356 ±
0.027 and χ² = 23.96 on 20; the paper's Table 9 has 0.356 (+0.028/−0.026) and 24.0 (20).

**What the theory sees.** Two redshifts per supernova: `z_cmb`, the cosmological redshift (CMB frame,
corrected for peculiar motion), and `z_hel`, the heliocentric redshift as observed. It returns
`mu_mag` = 5 log10(d_L) plus any constant. It never sees a magnitude. Here `z_hel` = `z_cmb` at each node.

**Scoring.** χ² with the published covariance after profiling one additive constant; 21 degrees of freedom.

| theory | verdict | closeness | χ² / dof | Δχ² vs best | σ |
|---|---|---|---|---|---|
| status-quo | PASS | 99.2% | 29.6 / 21 | +0.0 | 1.6 |
| milne | PASS | 99.0% | 39.3 / 21 | +9.8 | 2.6 |
| asymmetric-tensor | TENSION | 96.9% | 49.7 / 21 | +20.1 | 3.5 |
| eds | FAIL | 78.5% | 295.6 / 21 | +266.1 | 14.9 |
| tired-light | FAIL | 65.1% | 844.5 / 21 | +814.9 | 27.4 |
| newton | FAIL | 66.3% | 767.8 / 21 | +738.3 | 26.0 |

(2026-12-15.) Out of sample for the status-quo Ω_m = 0.295 (29.6, against 24.0 at its own best 0.356). Union3
alone does not exclude the empty universe (2.6σ); its errors are about twice those of the Pantheon+ nodes.

**Known weaknesses.**

- The compression is the authors' and it is built around the standard model: the nodes are perturbations
  about flat ΛCDM with Ω_m = 0.3, interpolated by a second-order spline fixed to zero at z = 0. Below the first
  node (z = 0.05) the shape is the reference model's. The authors validate the compression for wCDM models;
  a theory far from ΛCDM is represented less exactly, by an amount nobody has measured.
- The covariance is a posterior covariance from a Bayesian model with priors; it is treated as Gaussian.
- The closeness column is misleading here: the published covariance has a common mode of 0.09 mag (the
  unknown absolute magnitude), so every node looks uncertain by 0.09–0.12 mag although relative values are
  known to 0.01–0.03 mag. Closeness ignores correlations, so Milne scores 99.0% and is nevertheless 10 units
  of χ² worse. Read χ².
- No holdout within the eval.

**Selftest (2026-12-15).** noise: FAIL, closeness 2%, χ²/dof ≈ 5 × 10⁴. oracle: PASS at 100%, flagged
`lookup-like`. Mutation: FAIL, χ²/dof 97.
