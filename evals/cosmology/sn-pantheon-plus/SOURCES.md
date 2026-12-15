# Sources: sn-pantheon-plus

## Data

`data/pantheon_plus.csv`: 1590 supernova light curves, columns CID, IDSURVEY, zHD, zHEL,
m_b_corr, m_b_corr_err_DIAG.
`data/pantheon_plus_cov.npz`: their 1590 x 1590 STAT+SYS covariance (mag^2).

- **Files** (the Pantheon+SH0ES DataRelease, directory `Pantheon+_Data/4_DISTANCES_AND_COVAR`,
  as redistributed with cobaya):
  - `~/Uploads/21_cobaya-sn-data-union3-desy5-jla/sn_data/PantheonPlus/Pantheon+SH0ES.dat`
    (sha256 1cb0fc379ef066af..., 1701 rows + header)
  - `~/Uploads/21_cobaya-sn-data-union3-desy5-jla/sn_data/PantheonPlus/Pantheon+SH0ES_STAT+SYS.cov`
    (sha256 abf806d966485e64..., first line 1701, then 1701^2 values, row-major)
  - identical copies: `~/Uploads/16_datasets-cosmology-galaxies/cosmology/pantheonplus/` (checked with cmp).
- **Papers**: Scolnic et al., ApJ 938 (2022) 113, arXiv:2112.03863 (light curves, redshifts);
  Brout et al., ApJ 938 (2022) 110, arXiv:2202.04077 (distances, covariance, cosmology).
- **Extraction**: `python3 evals/cosmology/sn-pantheon-plus/extract.py`.  Nothing is typed by hand.
- **Selection**: zHD > 0.01, the cut of Brout et al. 2022 and of cobaya's `sn.pantheonplus`
  likelihood; 1590 of 1701 rows remain.  The Cepheid distances in the file (CEPH_DIST, MU_SH0ES)
  are not used.  Ten rows at zHD > 0.01 are flagged IS_CALIBRATOR (their hosts have Cepheid
  distances); they stay in as ordinary Hubble-flow supernovae, as in the standard selection.
- **Columns used**: zHD ("Hubble diagram" redshift: CMB frame with peculiar-velocity correction)
  is sent as `z_cmb`; zHEL (heliocentric) as `z_hel`; m_b_corr (SALT2 peak magnitude,
  standardised for stretch, colour and host mass, bias-corrected) is the observed value.
- **Covariance storage**: the release prints 8 decimals; the upper triangle of the selected block
  is stored as int32 = round(cov x 1e8), which is lossless.  The release differs from its own
  transpose in 778 entries by up to 3e-8 mag^2; the upper triangle is kept.

## What is scored

The unknown absolute magnitude (degenerate with H0) is one free offset, profiled analytically,
for every theory.  The capability returns mu = 5 log10(d_L H0/c); the eval compares m_b_corr
with mu + constant.

### Compression to 25 nodes (a judgment call; read this before comparing numbers)

The 1590 magnitudes are not scored one by one.  Data and
prediction are both projected with the same generalised-least-squares operator onto
piecewise-linear functions of log10(zHD) with nodes every 0.1 dex (25 nodes from z = 0.010 to
2.26), using the full covariance: b = P m, Cov(b) = (A^T C^-1 A)^-1, P = Cov(b) A^T C^-1.
The chi-squared of the 25 projected values is exactly the part of the full chi-squared that lies
in the span of the node functions.  Reason: with all 1590 points, chi-squared is dominated by
about 1565 degrees of freedom of single-object scatter that no smooth theory can change
(flat LambdaCDM 1403, Milne 1451, Einstein-de Sitter 2101, all for 1590 points), so a
difference of 48 in chi-squared between two smooth curves (nearly 7 sigma for one parameter) was
invisible to a goodness-of-fit verdict and to the skill score.  After projection the same
difference stands against 24 degrees of freedom.

| theory | chi2, all 1590 points (dof 1589) | chi2, 25 nodes (dof 24) | difference from flat LambdaCDM: full / nodes |
|---|---|---|---|
| flat LambdaCDM (Omega_m = 0.313, the joint train fit) | 1404.0 | 42.5 | 0 / 0 |
| Binyamin CLE law | 1449.0 | 86.5 | +45.0 / +44.0 |
| Milne | 1451.4 | 90.0 | +47.5 / +47.5 |
| Einstein-de Sitter | 2101.1 | 739.6 | +697.2 / +697.1 |

The differences between theories survive the compression to within 1 unit, while the
irreducible scatter term (about 1360 for every smooth curve) is removed.  With all 1590
points every theory except Einstein-de Sitter had p > 0.99 and skill 1.00.

The projection uses no fiducial cosmology and treats every theory alike; a theory whose m(z) had structure finer than 0.1 dex would be
tested only on its smooth part.  Checked: the flat-LambdaCDM verdict does not depend on the
spacing (p = 0.009, 0.008, 0.004, 0.016, 0.029 for 0.05, 0.1, 0.15, 0.2, 0.3 dex).  The largest
single pull under LambdaCDM is +3.3 sigma at the z = 1.15 node (about 8 supernovae).

## Model dependence of the "measurement"

- m_b_corr contains bias corrections from survey simulations that assume a reference cosmology
  (flat LambdaCDM/wCDM near the best fit) and a model of intrinsic scatter and dust; Brout et al.
  2022 propagate the dependence into the systematic covariance.  A theory with a very different
  m(z) would in principle need its own bias corrections.
- zHD includes peculiar-velocity corrections from a reconstruction of the local density field
  (2M++) that assumes linear perturbation theory in LambdaCDM; this matters at z < 0.05.
- The standardisation coefficients (stretch, colour, mass step) were fitted to the same data.

## Independence

Train.  Overlaps with sn-union3 (most of the same supernovae, different light-curve analysis)
and with the low-redshift anchors of sn-des-dovekie.

## Units

Magnitudes and redshifts are dimensionless; no conversion.
