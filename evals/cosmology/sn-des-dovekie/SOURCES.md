# Sources: sn-des-dovekie

## Data

`data/des_dovekie.csv`: 1820 supernovae, columns zHD, zHEL, MU, MUERR, IDSURVEY (row order of
the release, which is the order of the covariance).
`data/des_dovekie_covinv.npz`: inverse STAT+SYS covariance of MU, upper triangle, float32.

- **Files**:
  - `~/Uploads/21_cobaya-sn-data-union3-desy5-jla/sn_data/DES-Dovekie/DES-Dovekie_HD.csv`
    (sha256 c614821f2108f972..., 1820 rows)
  - `~/Uploads/21_cobaya-sn-data-union3-desy5-jla/sn_data/DES-Dovekie/covtot_inv_000.npz`
    (sha256 ffd3124b32148b13..., arrays `nsn` = 1820 and `cov` = 1,657,110 float32 values)
  - the same release, with its README and likelihood code:
    `~/Uploads/18_datasets-cosmology-addendum/cosmology-addendum/des-sn5yr/dovekie-main/`.
- **Papers**: DES Collaboration, ApJL 973 (2024) L14, arXiv:2401.02929 (DES-SN5YR);
  Vincenzi et al. 2024, arXiv:2401.02945 (analysis); Popovic et al., arXiv:2511.07517
  (DES-Dovekie: the same sample with corrected photometric calibration; the citation is the one
  given in the cobaya sn_data README).
- **Extraction**: `python3 evals/cosmology/sn-des-dovekie/extract.py`: five columns of the CSV
  are kept; the covariance file is a byte-identical copy.  Nothing is typed by hand.
- **Selection**: none; all 1820 rows (1623 DES supernovae with IDSURVEY = 10 at 0.06 < z < 1.14,
  and 197 low-redshift anchors from CfA, CSP and Foundation at z > 0.025).
- **Covariance**: the release provides the inverse covariance ("covtot_inv"), stat + sys,
  because that is what likelihood codes need.  The eval rebuilds the symmetric matrix from the
  upper triangle as the release's own likelihood code does
  (`DES-Dovekie-SN_Likelihood.py`, method build_covariance) and inverts it once on load.

## What is scored

MU is a distance modulus computed with a fiducial absolute magnitude and H0 = 70 km/s/Mpc
(README of the release), so only its shape is meaningful: one free offset, profiled
analytically, for every theory.  The capability returns mu = 5 log10(d_L H0/c) with zHD as
`z_cmb` and zHEL as `z_hel`.

### Compression to 18 nodes (a judgment call; read this before comparing numbers)

As in sn-pantheon-plus (see its SOURCES.md for the reasoning): data and prediction are
projected with the same generalised-least-squares operator onto piecewise-linear functions of
log10(zHD) with nodes every 0.1 dex (18 nodes from z = 0.025 to 1.14), using the full
covariance.  No fiducial cosmology enters.  The chi-squared of the 18 projected values is
exactly the part of the full chi-squared that lies in the span of the node functions.

| theory | chi2, all 1820 points (dof 1819) | chi2, 18 nodes (dof 17) | difference from flat LambdaCDM: full / nodes |
|---|---|---|---|
| flat LambdaCDM (Omega_m = 0.313, frozen from train) | 1632.7 | 16.3 | 0 / 0 |
| Binyamin CLE law | 1662.4 | 45.4 | +29.7 / +29.1 |
| Milne | 1664.8 | 48.5 | +32.1 / +32.3 |
| Einstein-de Sitter | 2558.5 | 942.0 | +925.8 / +925.7 |

With all 1820 points every theory except Einstein-de Sitter had p > 0.99.  (Numbers in the
table are for parameters held exactly at their train values; the harness additionally
propagates the uncertainty of train-fitted parameters, which lowers the flat-LambdaCDM value
to 15.6.)

## Model dependence of the "measurement"

- The high-redshift sample is photometrically classified; MUERR and the covariance include the
  probability of contamination by core-collapse supernovae (BEAMS), which comes from simulations.
- Bias corrections assume a reference cosmology and intrinsic-scatter model; the dependence is
  part of the systematic covariance.
- zHD includes a peculiar-velocity correction (matters for the low-redshift anchors only).

## Independence

Test.  The 1623 DES supernovae are independent of Pantheon+ apart from a common subset of
objects in the earlier DES 3-year spectroscopic sample, analysed there with different
photometry.  The 197 low-redshift anchors are largely the same objects as in Pantheon+.

## Units

Magnitudes and redshifts are dimensionless; no conversion.
