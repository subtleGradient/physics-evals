# Sources: bao-sdss

## Data

`data/bao_sdss.csv`: 13 rows, columns tracer, z, kind (DM, DH or DV, each divided by r_d),
value, sigma (sqrt of the covariance diagonal, for reading only).
`data/bao_sdss_cov.txt`: 13 x 13 covariance, block diagonal by tracer.

All files are in `~/Uploads/20_cobaya-bao-data-sdss-eboss-desi/bao_data/` (the likelihood inputs
released by the collaborations for CosmoMC/cobaya) except where stated.

| rows | tracer, z_eff | source file(s) | how |
|---|---|---|---|
| 1 | MGS, 0.15, D_V/r_d | Alam et al. 2021, arXiv:2007.08991, Table III, row "DV(z)/rd", column MGS: 4.47 +- 0.17 (`~/Uploads/35_reference-pdfs-3/2007.08991_eBOSS-DR16-cosmology.pdf`, page 10) | read from the PDF by `pdftotext -layout` inside extract.py and asserted |
| 2-5 | BOSS DR12 LRG, 0.38 and 0.51, D_M/r_d and D_H/r_d | `sdss_DR12_LRG_BAO_DMDH.dat`, `sdss_DR12_LRG_BAO_DMDH_covtot.txt` | copied |
| 6-7 | eBOSS DR16 LRG, 0.698 | `sdss_DR16_LRG_BAO_DMDH.dat`, `sdss_DR16_LRG_BAO_DMDH_covtot.txt` | copied |
| 8-9 | eBOSS DR16 QSO, 1.48 | `sdss_DR16_QSO_BAO_DMDH.txt`, `sdss_DR16_QSO_BAO_DMDH_covtot.txt` | copied |
| 10-11 | eBOSS DR16 Lya auto, 2.334 | `sdss_DR16_LYAUTO_BAO_DMDHgrid.txt` (50 x 50 likelihood grid) | mean and covariance of the grid |
| 12-13 | eBOSS DR16 Lya x QSO, 2.334 | `sdss_DR16_LYxQSO_BAO_DMDHgrid.txt` (50 x 50 likelihood grid) | mean and covariance of the grid |

- **Extraction**: `python3 evals/cosmology/bao-sdss/extract.py`.  Nothing is typed by hand; the
  MGS value is parsed from the PDF text and the script asserts it.
- **Papers**: Ross et al. 2015 (MGS, arXiv:1409.3242); Alam et al. 2017 (BOSS DR12,
  arXiv:1607.03155); Alam et al. 2021 (eBOSS DR16 compilation, arXiv:2007.08991) and the
  tracer papers cited there.  These are the "BAO-only" measurements of Table III.

## Judgment calls

- **Lyman-alpha: Gaussian approximation.**  The two Lya likelihoods are released as grids and
  are mildly non-Gaussian.  The eval scores Gaussian chi-squared, so each grid is replaced by
  its first two moments: auto D_M/r_d = 37.65 +- 1.73, D_H/r_d = 8.93 +- 0.27, correlation -0.48;
  cross 37.54 +- 1.61, 9.08 +- 0.29, correlation -0.44.  Table III of Alam et al. quotes
  37.6 +- 1.9, 8.93 +- 0.28 and 37.3 +- 1.7, 9.08 +- 0.34 (without correlations).  The grids
  reach at most 1e-3 of the peak likelihood at their edges, so truncation is negligible.
  The two Lya measurements are treated as independent, as in the eBOSS analysis.
- **eBOSS ELG (z = 0.85) is left out.**  Its D_V/r_d likelihood
  (`sdss_DR16_ELG_BAO_DVtable.txt`) is strongly non-Gaussian: it is still 19% of its peak at the
  lower edge of the table, its mean and standard deviation are 17.96 +- 1.06 while Table III
  quotes 18.33 +0.57 -0.62.  No Gaussian does it justice, and it is the least precise point.
- **MGS from the paper's table**, because the released file (`sdss_MGS_prob.txt`) lists 399
  chi-squared values without the axis they belong to.
- **Which files**: the BAO-only results, not the "BAOplus" files that combine BAO with
  redshift-space distortions (those need a growth-rate prediction).

## Model dependence of the "measurement"

BAO analyses convert angles and redshifts to distances with a fiducial LambdaCDM cosmology and
fit a LambdaCDM template for the shape of the feature; the quoted D/r_d are the dilation
parameters times the fiducial values.  Tests in the cited papers show the results are
insensitive to the fiducial choice within LambdaCDM-like models (below the statistical error).
For a theory with a very different distance-redshift relation, or a BAO feature of different
shape, that has not been demonstrated.  Reconstruction also assumes a growth rate near GR's.

## Independence

Train.  The BOSS LRG samples and the DESI LRG samples of bao-desi-dr2 overlap in sky and
redshift (BOSS z = 0.51 and DESI LRG1 z = 0.51 in particular), so the two evals are not
statistically independent, although the instruments, targets and analyses differ.

## Units

All values are dimensionless ratios; no conversion.
