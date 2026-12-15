# cosmology/cosmic-chronometers

**Question.** How fast was the universe expanding at fifteen redshifts between 0.18 and 1.97? Absolute, in
km/s/Mpc: this is the one eval of the pack in which the Hubble constant is part of the answer.

**Why these data.** The differential-age method reads H(z) = −(1 + z)⁻¹ dz/dt from the age difference of
passively evolving galaxies at neighbouring redshifts. No distance, no standard candle, no sound horizon
and no integral over the expansion history enters, so it is the most direct and most theory-neutral
measurement of the expansion rate there is. Its cost is a dependence on stellar physics, and large errors.

**Data.** The 15 measurements of Moresco et al. 2012, Moresco 2015 and Moresco et al. 2016, reduced with
the BC03 stellar population models, as tabulated by the author, with the covariance of Moresco et al. 2020
(arXiv:2003.07362) built exactly as in the author's notebook:

    Cov = diag(errHz²) + Cov_IMF + Cov_SPS(odd one out),      Cov_X,ij = H_i f_X(z_i) H_j f_X(z_j)

`errHz` holds the statistical and metallicity terms; the two systematic terms are fully correlated across
redshift, with fractional sizes f_X(z) (0.2–0.5% for the IMF, 2.3–9.9% for the population-synthesis model
excluding the most discrepant one) interpolated from the paper's table. Vendored in
`data/cosmic-chronometers/`. Total errors run from 7% (z = 0.18) to 27% (z = 1.97).

**What the theory sees.** Fifteen redshifts. It returns H in km/s/Mpc.

**Scoring.** χ² with that covariance, nothing profiled. The prior is uniform so that the published Gaussian
errors are used as they are.

| theory | verdict | closeness | χ² / dof | Δχ² vs best | σ |
|---|---|---|---|---|---|
| status-quo | PASS | 98.7% | 6.3 / 15 | +0.0 | 0.0 |
| milne | PASS | 85.4% | 16.1 / 15 | +9.8 | 0.9 |
| asymmetric-tensor | PASS | 86.0% | 15.6 / 15 | +9.2 | 0.8 |
| eds | PASS | 94.2% | 20.3 / 15 | +14.0 | 1.4 |
| tired-light | ABSTAIN | | | | |
| newton | ABSTAIN | | | | |

(2026-12-15.) The Hubble constants are each theory's joint fit to all counted cosmology evals it answers
(status-quo 68.85, milne 71.7, eds 46.85 km/s/Mpc); this eval is one of them but decides none: alone it
gives 68 ± 4 for flat ΛCDM, 61.5 ± 3.6 for Milne and 47.5 ± 2.8 for Einstein–de Sitter. The asymmetric-tensor
value (c/K = 71.4) was fitted by its author to supernovae with the SH0ES calibration.

**What this eval can and cannot do.** With these errors it cannot separate the expansion histories: a
linear H0(1 + z), ΛCDM and even (1 + z)^(3/2) all fit once H0 is free. It ranks them, and it
pins H0 to ±4 km/s/Mpc independently of both the distance ladder and the CMB. Its value in the suite is as
an independent check of the absolute scale of any theory that states H0: it sits between the CMB-anchored
and the ladder-anchored values and excludes neither.

**Known weaknesses.**

- Stellar population models are the clock. The same spectra reduced with the M11 models give values 5–8%
  higher at twelve redshifts and 16–26% lower at two; the covariance's "odd one out" term leaves out the
  most discrepant model by construction. The authors' "extra-conservative" covariance is larger.
- Only 15 points from one group, because only they have a published covariance. The 32-point compilation
  common in the literature is not on this machine and has no common covariance.
- One case, no holdout.
- The closeness of a theory with a wrong H0 but the right shape is penalised at every redshift.

**Selftest (2026-12-15).** noise: FAIL, closeness 14%, χ²/dof ≈ 160. oracle: PASS at 100%, flagged
`lookup-like`. Mutation: FAIL, χ²/dof 9.2.
