# cosmology/desi-dr1-bao

**Question.** As [cosmology/desi-dr2-bao](../desi-dr2-bao/README.md), with the first year of DESI data.

**Status: shown, not counted** (`counts: false`): the DR1 sample is contained in DR2. Kept for two reasons.
It is the data set the asymmetric-tensor manuscripts quote, so their claim can be checked on the numbers
they used; and it shows how verdicts move when one survey triples its data.

**Data.** DESI DR1 (DESI Collaboration 2024, arXiv:2404.03002): 12 numbers at 7 redshifts (the quasars give
only D_V/r_d in DR1), with covariance. Vendored in `data/desi-bao/dr1/`.

**What the theory sees.** For each measurement a redshift `z_eff` and a name in `quantity`:
`DM_over_rd` (transverse comoving distance), `DH_over_rd` (c/H, the radial distance per unit redshift) or
`DV_over_rd` (the volume average (z D_M² D_H)^(1/3)). It returns one number per element, in units of the
ruler or in any other unit: one common factor is profiled.

**Scoring.** As for DR2: log10, one common scale profiled, 11 degrees of freedom. Errors are 1.3–3% here,
so the log-space linearisation matters slightly more. Literature check: flat ΛCDM fitted to this eval
gives Ω_m = 0.294 ± 0.015 and χ² = 12.37 in log space; the paper has 12.66 for 12 points and 2 parameters,
Ω_m = 0.295 ± 0.015.

| theory | verdict | closeness | χ² / dof | Δχ² vs best | σ |
|---|---|---|---|---|---|
| status-quo | PASS | 95.9% | 12.4 / 11 | +0.0 | 1.0 |
| milne | FAIL | 80.5% | 185.4 / 11 | +173.0 | 12.1 |
| asymmetric-tensor | FAIL | 72.2% | 241.4 / 11 | +229.0 | 14.2 |
| eds | FAIL | 60.8% | 521.1 / 11 | +508.8 | 21.7 |
| tired-light | FAIL | 90.0% | 76.9 / 11 | +64.5 | 6.9 |
| newton | FAIL | 46.6% | 3729.5 / 11 | +3717.1 | 60.5 |

(2026-12-15.) Exact linear-space values: 12.75 (status-quo, whose Ω_m = 0.295 happens to be DR1's own best
value), 194 (Milne), 257 (CLE), 495 (EdS).

**On the manuscript's DR1 claim.** The CLE Preprint reports χ²_DM = 24.7 for the transverse D_M/r_d measurements
at z ≤ 1.5 with K/r_d fixed to 30.24, and presents it as reproducing the transverse BAO scale. This eval uses all twelve DR1
numbers with their covariance and frees the scale (profiled value 30.1, close to the manuscript's): the
transverse and radial measurements cannot be fitted together, χ² = 241 on 11.

**Known weaknesses.** As for DR2. Out of sample for the status-quo Ω_m, but not independent of DR2.

**Selftest (2026-12-15).** noise: FAIL, closeness 7%, χ²/dof ≈ 3.5 × 10³. oracle: PASS at 100%, flagged
`lookup-like`. Mutation: FAIL, χ²/dof 8.0.
