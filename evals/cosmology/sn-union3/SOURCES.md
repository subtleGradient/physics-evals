# Sources: sn-union3

## Data

`data/union3.csv`: 22 rows, columns node, zcmb, zhel, mb, sigma (sigma = sqrt of the covariance
diagonal, for reading only).
`data/union3_cov.txt`: 22 x 22 covariance of mb in mag^2.

- **Files**:
  - `~/Uploads/21_cobaya-sn-data-union3-desy5-jla/sn_data/Union3/lcparam_full.txt`
    (sha256 a840fe71c606bda1...; columns name, zcmb, zhel, dz, mb, ...; only name, zcmb, zhel, mb are non-zero)
  - `~/Uploads/21_cobaya-sn-data-union3-desy5-jla/sn_data/Union3/mag_covmat.txt`
    (sha256 64c79abd24bf5154...; first line 22, then 484 values)
- **Paper**: D. Rubin et al., "Union Through UNITY: Cosmology with 2,000 SNe Using a Unified
  Bayesian Framework", arXiv:2311.12098
  (`~/Uploads/35_reference-pdfs-3/2311.12098_Union3-UNITY.pdf`), Sec. 5 "spline-interpolated
  distance moduli" and Fig. 25.
- **Extraction**: `python3 evals/cosmology/sn-union3/extract.py` (reformatting only).

## What the numbers are

Not single supernovae.  The Union3 authors fit, inside their hierarchical model UNITY1.5,
additive perturbations to the distance moduli of a flat LambdaCDM model with Omega_m = 0.3 at
22 redshift nodes (steps of 0.05 up to z = 0.8, then 0.1 or every 10 supernovae), interpolated
with a second-order spline; they publish the posterior median distance modulus at the nodes and
its covariance.  The reference model only defines the baseline to which perturbations are
added, so the node values are meant to be model-independent, but the standardisation, selection
and outlier model of UNITY were inferred jointly with them.  zcmb = zhel in the file.

The common diagonal term of about 0.0081 mag^2 in the covariance is the uncertainty of the
absolute magnitude; the eval profiles one free offset for every theory anyway.

## Independence

Test.  Union3 (2087 supernovae from 24 data sets) shares most of its supernovae with Pantheon+,
but the light-curve fitting (SALT3), standardisation and statistical framework are independent.
It tests whether a conclusion survives a different analysis of largely the same photons, not
new photons.

## Units

Magnitudes and redshifts are dimensionless; no conversion.
