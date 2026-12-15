# cosmology/sdss-eboss-bao

**Question.** As [cosmology/desi-dr2-bao](../desi-dr2-bao/README.md), measured by a different telescope,
instrument and pipeline: two decades of the Sloan surveys.

**Status: shown, not counted** (`counts: false`). SDSS and DESI observe overlapping volumes, so their
measurements are correlated by an unpublished amount, and DESI DR2 is now more precise at every redshift.

**Data.** The BAO-only measurements of eBOSS Collaboration 2021 (arXiv:2007.08991, Table III): 13 numbers at 6
redshifts.

| tracer | z | numbers | source of mean and covariance |
|---|---|---|---|
| Main Galaxy Sample | 0.15 | D_V/r_d | Table III, typed (`data/sdss-bao/eboss_dr16_table3.yaml`) |
| BOSS DR12 galaxies | 0.38, 0.51 | D_M/r_d, D_H/r_d each | distributed files, 4 × 4 covariance |
| eBOSS LRG | 0.698 | D_M/r_d, D_H/r_d | distributed files |
| eBOSS quasars | 1.48 | D_M/r_d, D_H/r_d | distributed files |
| Lyα auto-correlation | 2.33 | D_M/r_d, D_H/r_d | Table III, typed; correlation −0.48 from the published likelihood grid |
| Lyα × quasar | 2.33 | D_M/r_d, D_H/r_d | Table III, typed; correlation −0.44 from the grid |

**Left out: the emission-line galaxies (z = 0.85).** The collaboration states that their likelihood is "not
well-described by a Gaussian distribution" and uses the full likelihood; the published table is still at 19%
of its maximum at its lower edge. A Gaussian scorer would punish theories that predict a small D_V there
far more than the data do. Rather than invent an error model, the point is omitted.

**What the theory sees.** For each measurement a redshift `z_eff` and a name in `quantity`:
`DM_over_rd` (transverse comoving distance), `DH_over_rd` (c/H, the radial distance per unit redshift) or
`DV_over_rd` (the volume average (z D_M² D_H)^(1/3)). It returns one number per element, in units of the
ruler or in any other unit: one common factor is profiled.

**Scoring.** log10, one common scale profiled (see the DR2 README for why), 12 degrees of freedom. Literature
check: flat ΛCDM fitted to this eval gives Ω_m = 0.299 ± 0.017 and χ² = 10.0.

| theory | verdict | closeness | χ² / dof | Δχ² vs best | σ |
|---|---|---|---|---|---|
| status-quo | PASS | 97.2% | 10.1 / 12 | +0.0 | 0.5 |
| milne | FAIL | 82.0% | 116.9 / 12 | +106.8 | 9.0 |
| asymmetric-tensor | FAIL | 79.4% | 151.9 / 12 | +141.8 | 10.6 |
| eds | FAIL | 67.8% | 402.3 / 12 | +392.2 | 18.8 |
| tired-light | TENSION | 90.6% | 35.2 / 12 | +25.1 | 3.5 |
| newton | FAIL | 42.1% | 2809.5 / 12 | +2799.4 | 52.3 |

(2026-12-15.) Exact linear-space values: 10.2 (status-quo), 132 (Milne), 176 (CLE), 343 (EdS). Out of sample
for the status-quo Ω_m.

**Known weaknesses.**

- The error model is partly ours: Gaussian approximations from Table III for three of the six blocks, with a
  correlation coefficient taken from a likelihood grid. The collaboration's own summary χ² (Sec. VI: 11.0 for the 14 BAO-only numbers) makes
  the same approximation, but its parameter fits do not. Far from the best fit the Gaussian form and the
  true likelihood differ; the verdicts above are not close calls.
- The two Lyα measurements share forests and are treated as independent, as in the collaboration's
  likelihoods.
- Everything under `theory_laden` for DESI applies (fiducial cosmology, template, reconstruction).
- The typed numbers (five) have been read once from the PDF text; they await a second reader.

**Selftest (2026-12-15).** noise: FAIL, closeness −6%, χ²/dof ≈ 5 × 10³. oracle: PASS at 100%, flagged
`lookup-like`. Mutation: FAIL, χ²/dof 6.7.
