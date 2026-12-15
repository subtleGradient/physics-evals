# Sources: bao-desi-dr2

## Data

`data/bao_desi_dr2.csv`: 13 rows, columns tracer, z, kind (DM, DH or DV, each divided by r_d),
value, sigma (sqrt of the covariance diagonal, for reading only).
`data/bao_desi_dr2_cov.txt`: 13 x 13 covariance (D_M and D_H of one tracer are correlated;
tracers are independent).

- **Files** (the DESI DR2 BAO release for cobaya):
  - `~/Uploads/20_cobaya-bao-data-sdss-eboss-desi/bao_data/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt`
    (sha256 9ac154ab583ce759...)
  - `~/Uploads/20_cobaya-bao-data-sdss-eboss-desi/bao_data/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt`
    (sha256 252a143274c8a07c...)
- **Papers**: DESI Collaboration, "DESI DR2 Results II: Measurements of Baryon Acoustic
  Oscillations and Cosmological Constraints", arXiv:2503.14738; "DESI DR2 Results I: Baryon
  Acoustic Oscillations from the Lyman Alpha Forest", arXiv:2503.14739 (citations as given in
  the bao_data README; these two PDFs are not in ~/Uploads).
- **Extraction**: `python3 evals/cosmology/bao-desi-dr2/extract.py` (reformatting only; the
  quantity labels "DM_over_rs" etc. of the release mean D_M/r_d etc.).  The tracer names in the
  CSV (BGS, LRG1, LRG2, LRG3+ELG1, ELG2, QSO, Lya) are labels added by the script from the
  redshifts, for the reader; they are not used in scoring.
- **Selection**: none; all 13 values.

## Model dependence of the "measurement"

As for bao-sdss: distances are measured relative to a fiducial LambdaCDM cosmology with a
LambdaCDM template for the BAO feature, and published as D/r_d.  DESI tested the fiducial
dependence within LambdaCDM-like and w0waCDM models.  The Gaussian summary is DESI's own.

## Independence

Test.  Parameters are frozen from bao-sdss and sn-pantheon-plus.  DESI and BOSS/eBOSS
observed overlapping volumes with different instruments and target selections; the
measurements are correlated at a level the collaborations consider small but not zero.

## Units

All values are dimensionless ratios; no conversion.
