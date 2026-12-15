# cosmology/desi-dr2-bao

**Question.** The acoustic feature in the clustering of galaxies, quasars and intergalactic gas is a ruler
of one comoving length. How do its angular size and its extent in redshift change between z = 0.3 and 2.33?

**Data.** DESI DR2 (DESI Collaboration 2025, arXiv:2503.14738, Table IV): 13 numbers at 7 effective
redshifts — D_V/r_d for the bright galaxies (z = 0.295) and the pair D_M/r_d, D_H/r_d for LRG1, LRG2,
LRG3+ELG1, ELG2, quasars and the Lyman-α forest — with the collaboration's covariance (each pair is
anti-correlated at −0.4 to −0.5; tracers are independent). Errors from 0.75% (D_M at z = 0.93) to 4% (D_H of the quasars). Vendored in
`data/desi-bao/dr2/`; the values agree with the paper's table.

**What the theory sees.** For each measurement a redshift `z_eff` and a name in `quantity`:
`DM_over_rd` (transverse comoving distance), `DH_over_rd` (c/H, the radial distance per unit redshift) or
`DV_over_rd` (the volume average (z D_M² D_H)^(1/3)). It returns one number per element, in units of the
ruler or in any other unit: one common factor is profiled.

**The sound horizon is not asked.** The data are distances divided by r_d. Standard cosmology computes r_d
from the baryon and matter densities and early-universe physics; most rival theories have no such
calculation. Instead of demanding it, the eval gives every theory the ruler's length for free: the prior is
`loguniform`, so the scorer works in log10, and `free_offset` then profiles an additive constant in log10,
which is one common multiplicative factor c/(H0 r_d). What remains is what uncalibrated BAO measure: the
shape of the distance–redshift relation over 0.3 < z < 2.3 and the ratio D_M/D_H at each redshift
(Alcock–Paczynski), which needs neither r_d nor H0. The price: ΛCDM's own prediction of r_d is not tested
here, and a theory is not rewarded for having one.

**Scoring.** χ² in log10 with the covariance linearised (for a good fit this changes χ² by well under 1%
here), one scale profiled: 12 degrees of freedom. Literature check: flat ΛCDM with Ω_m fitted to this eval
gives Ω_m = 0.297 ± 0.009 and χ² = 10.26; the paper has χ²/dof = 10.2/(13 − 2) and 0.2975 ± 0.0086.

| theory | verdict | closeness | χ² / dof | Δχ² vs best | σ |
|---|---|---|---|---|---|
| status-quo | PASS | 97.1% | 10.3 / 12 | +0.0 | 0.5 |
| milne | FAIL | 70.8% | 530.7 / 12 | +520.4 | 21.9 |
| asymmetric-tensor | FAIL | 65.1% | 700.0 / 12 | +689.6 | 25.4 |
| eds | FAIL | 58.1% | 1524.2 / 12 | +1513.8 | 38.2 |
| tired-light | FAIL | 90.6% | 172.2 / 12 | +161.9 | 11.5 |
| newton | FAIL | 41.5% | 10696.6 / 12 | +10686.3 | 103.0 |

(2026-12-15.) With the exact linear-space profile of the scale the numbers are 10.35 (status-quo), 569
(Milne), 757 (CLE), 1420 (EdS): the log-space score changes badly failing fits by 7–8% and no verdict.
Profiled scales c/(H0 r_d): 29.47 ± 0.08 (status-quo), 30.6 (Milne), 30.0 (CLE), 40.7 (EdS). For status-quo
the ruler it computes from the early universe gives 29.47:
[cosmology/desi-dr2-bao-absolute](../desi-dr2-bao-absolute/README.md) tests that without the free scale.

This is the sharpest eval of the pack. The three coasting or decelerating models fail by more than 20σ on 13
numbers, and mostly through the Alcock–Paczynski ratios, which have no free constant at all. The CLE
manuscript assigns different distance laws to D_M and D_H; the resulting ratio D_M/D_H = (1 + z)[z/2 +
ln(2z + 1)/4] is too large at every redshift above 0.51.

**Known weaknesses.**

- `theory_laden` in [eval.yaml](eval.yaml): a fiducial ΛCDM model converts redshifts to separations and
  supplies the template; reconstruction uses a fiducial growth rate. The collaboration's tests of
  fiducial-model independence cover models near ΛCDM (0.1–0.2% assigned), not the models that fail here.
  For those, the numbers should be read as "ΛCDM-template BAO"; the failures are far larger than any
  plausible template effect, but that is an argument, not a measurement.
- A theory without a standard ruler has no natural answer and should abstain.
- One case, no holdout. The status-quo Ω_m was fitted on this eval (jointly with the other counted evals);
  [cosmology/sdss-eboss-bao](../sdss-eboss-bao/README.md) and
  [cosmology/desi-dr1-bao](../desi-dr1-bao/README.md) are the nearest out-of-sample tests, neither independent.

**Selftest (2026-12-15).** noise: FAIL, closeness 2%, χ²/dof ≈ 2 × 10⁴. oracle: PASS at 100%, flagged
`lookup-like`. Mutation: FAIL, χ²/dof 6.8.
