# Sources: h0-distance-ladder

An open problem (`reference: null`): the accepted theory, with H0 fixed by BAO and the BBN
baryon density, fails this eval.  That is the "Hubble tension".

## Data

`data/ladder.csv`: 354 rows, columns role (cal or hf), CID, zHD, zHEL, m_b_corr, CEPH_DIST.
`data/ladder_cov.npz`: their 354 x 354 STAT+SYS covariance (mag^2).

- **Files** (Pantheon+SH0ES DataRelease, as redistributed with cobaya):
  - `~/Uploads/21_cobaya-sn-data-union3-desy5-jla/sn_data/PantheonPlus/Pantheon+SH0ES.dat`
    (sha256 1cb0fc379ef066af...)
  - `~/Uploads/21_cobaya-sn-data-union3-desy5-jla/sn_data/PantheonPlus/Pantheon+SH0ES_STAT+SYS.cov`
    (sha256 abf806d966485e64...)
- **Papers**: Riess et al., ApJL 934 (2022) L7, arXiv:2112.04510 (SH0ES: Cepheid distances,
  calibrator and Hubble-flow selection); Brout et al., ApJ 938 (2022) 110, arXiv:2202.04077
  (the combined Pantheon+SH0ES likelihood and covariance).  Neither PDF is in ~/Uploads; the
  description of the columns below follows the file header and cobaya's
  `sn.pantheonplusshoes` likelihood, and the numerical cross-checks below.
- **Extraction**: `python3 evals/cosmology/h0-distance-ladder/extract.py`.  Nothing is typed by hand.
- **Rows**:
  - `cal`: the 77 rows with IS_CALIBRATOR = 1 (light curves of 42 supernovae in 37 hosts;
    CEPH_DIST is the SH0ES Cepheid distance modulus of the host, 37 distinct values);
  - `hf`: the 277 rows with USED_IN_SH0ES_HF = 1 (0.0234 <= zHD <= 0.1490), the Hubble-flow
    sample SH0ES used.  No row has both flags.
- **Covariance**: the selected block of the release matrix, stored losslessly as
  int32 = round(cov x 1e8) (upper triangle).  For calibrator rows the release matrix is the
  covariance of m_b_corr - CEPH_DIST (it contains the Cepheid distance covariance).
  Cross-check: the generalised-least-squares mean of m_b_corr - CEPH_DIST over the 77
  calibrator rows with this block is -19.249 +- 0.030 mag, the SH0ES absolute magnitude.

## What is scored

Two numbers with a 2 x 2 covariance, and one free offset (the absolute magnitude M):

1. the mean of m_b_corr - CEPH_DIST over the calibrators (this is M);
2. the mean of m_b_corr - 5 log10(zHD) over the Hubble-flow rows, which a theory predicts as
   M + [mu(z) - 5 log10(z)] + 5 log10(c / (H0 x 10 pc)), with mu from
   `cosmology.distance_modulus` (the theory's own shape) and H0 from `cosmology.hubble_constant`.

Both means are generalised-least-squares means with the full 354 x 354 covariance, applied
identically to data and prediction.  After profiling M one degree of freedom remains: does
the theory's H0 agree with the ladder?  The result in familiar units, for the record: with a
flat LambdaCDM shape (Omega_m = 0.313) the two numbers agree for H0 = 73.5 +- 1.05 km/s/Mpc
(Brout et al. 2022 quote 73.6 +- 1.1 from the full sample; Riess et al. 2022 73.04 +- 1.04);
with an E = 1 + z shape, 72.5 +- 1.0; with an Einstein-de Sitter shape, 71.5 +- 1.0.  The
standard theory arrives with H0 = 67.5 +- 1.0 km/s/Mpc from bao-sdss.  With H0 held exactly
at 67.5 the chi-squared is 35 (5.9 sigma); the harness adds the uncertainty of parameters
fitted on train evals to the covariance, which gives chi-squared 17.5 (4.2 sigma), the usual
statement of the tension between BAO + BBN and the distance ladder.

## What the ladder assumes (plainly)

1. **Geometry at the bottom.**  Cepheid luminosities are calibrated with Gaia parallaxes of
   Milky Way Cepheids, detached eclipsing binaries in the LMC and the water-maser distance to
   NGC 4258.  Euclidean geometry and standard stellar astrophysics at distances below 10 Mpc.
2. **Cepheids are the same everywhere** once period, colour (Wesenheit magnitude) and
   metallicity are accounted for, and crowding corrections in distant hosts are right.
3. **Supernovae are the same everywhere**: the standardised SN Ia in the 37 calibrator hosts
   have the same absolute magnitude as those in the Hubble flow (SH0ES restricts both samples
   to late-type hosts for that reason).
4. **Redshifts are cosmological** after the peculiar-velocity corrections in zHD
   (the lower cut z > 0.023 limits their effect).
5. **Photon number is conserved** between z = 0.15 and here (the flux-distance relation).
6. The eval itself adds no cosmological assumption: between z = 0.023 and 0.15 each theory's
   own distance-redshift shape is used.

If any of 1-4 fails at the 0.15 mag level, the eval measures that failure, not H0.  CEPH_DIST
was derived by SH0ES in a global fit that also used these supernovae; the covariance accounts
for it.

## Role and caveats

- Test, never train.  A theory whose H0 is a free number not fixed by a train eval is
  calibrated here (together with cosmic-chronometers) and the harness flags it
  "fitted on test": for such a theory this eval is not a test.
- The 277 Hubble-flow supernovae are a subset of sn-pantheon-plus (train).  There only the
  shape is used, with a free offset; here only the offset is used.  The two evals use
  orthogonal information.
- Other ladders (TRGB, JAGB) give lower H0 with larger errors; they are not in ~/Uploads.

## Units

H0 arrives in s^-1.  The eval forms d = c/H0 in metres with c = 299792458 m/s and divides by
10 pc = 3.0856775814913673e17 m (IAU parsec) inside the logarithm.  Magnitudes otherwise.
