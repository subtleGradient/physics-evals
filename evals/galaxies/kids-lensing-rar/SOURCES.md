# kids-lensing-rar: sources and choices

## Files

- `~/Uploads/32_kids-lensing-rar-brouwer2021/brouwer2021_rar.tar`, members
  `Fig-4-5-C1_RAR-KiDS-isolated_Nobins.txt` (profile) and `Fig-4-5-C1_RAR-KiDS-isolated_covmatrix.txt` (covariance), and
  `brouwer2021_rar_README.txt` beside it.
- Paper: M. M. Brouwer et al. 2021, A&A 650, A113, arXiv:2106.11677,
  `~/Uploads/35_reference-pdfs-3/2106.11677_Brouwer-KiDS1000-weak-lensing-RAR.pdf` (read with pdftotext).

## How `data/` is made

`python3 evals/galaxies/kids-lensing-rar/extract.py`.  As the README prescribes, the excess surface density and its
error are divided by the shear-calibration factor (column "bias", 0.985) and the covariance by its bias
column.  The script asserts that the square root of the covariance diagonal equals the quoted errors.
Of the 15 bins, the 7 with g_bar > 1e-13 m/s^2 are kept.  Paper Sect. 5.2: with photometric redshifts the
isolation criterion "is no longer reliable when g_bar < 1e-13 m/s^2" (R > 0.3 Mpc/h70), where missed
satellites raise the signal by about 30 per cent.

`esd.txt`: g_bar [m/s^2], ESD_t and its error [M_sun/pc^2], and the cross component ESD_x (a null test,
not used).  `cov.txt`: covariance of ESD_t.  Both for h70 = 1.

## What is compared

The observable is the excess surface density itself.  The theory's g_lens is converted with
ESD = g_lens / (4 G) (paper Eq. 7; README), so scoring is linear in the measured quantity with the
full covariance.  Lenses: about 260 000 KiDS-bright galaxies (1006 square degrees) with photometric redshifts, selected as isolated (no neighbour with more than 10 per cent of the lens's stellar mass within 3 Mpc/h70; paper Sect. 3.3 and Appendix A).

## Nuisance: the stellar mass scale

Paper Sect. 3.3: "it has been found impossible to constrain stellar masses to within better than a
systematic uncertainty of Delta M* ~ 0.2 dex when applying different methods".  The eval profiles one
common shift of log10 g_bar with a Gaussian prior of 0.2 dex, identically for every theory.  The paper
shows the same effect as a band (Fig. 4).

## Model dependence (read before interpreting)

- **g_bar is not measured at the lens; it is G M_gal / R^2** with M_gal = stars + cold gas as a point
  mass (paper Sect. 2.2, 3.3).  Stellar masses are from nine-band photometry with a Chabrier IMF; the
  cold gas is a scaling relation.
- **Hot gas is not included.**  The paper (Sect. 5.2, Fig. 4) shows that an isothermal hot-gas halo with
  a mass equal to the stellar mass would move the low-acceleration points to higher g_bar and steepen
  the relation below g_bar ~ 1e-14 m/s^2; it calls this "only a rough order of magnitude estimate".
  The release contains that variant (`Fig-4_RAR-KiDS-isolated_hotgas_*`); it is not used here.
- **The excess surface density assumes general relativity's lensing formalism and a cosmology**:
  distances from a flat LambdaCDM model with H0 = 70 km/s/Mpc, Omega_m = 0.2793 (paper Sect. 1).  At the
  lens redshifts (0.1 to 0.5) the paper calls the effect of the cosmological parameters "small".
  Quantities scale with h70 as labelled in the files.
- **g_lens = 4 G ESD equals v^2/R only for an isothermal profile** (paper Eq. 3-7).  The capability
  defines g_lens operationally as 4 G ESD, so this is part of the question, not a correction.
- **The adapter** used by theories that state only g_obs(g_bar) assumes that light responds to the same
  potential as matter with the GR factor of two, and sets g_lens(g_bar) = g_obs(g_bar).  For MOND at
  these accelerations the profile is isothermal to a few per cent.  A theory with a different law for
  light must answer `gravity.weak_field.lensing_acceleration_relation` directly.
- Early- and late-type lenses differ in this measurement (paper Sect. 5.4); the stack used here mixes
  them.

## A discrepancy I could not resolve

With the released profile and covariance and the paper's Eq. 26, the extrapolated McGaugh et al. (2016)
function with a0 = 1.2e-10 m/s^2 gives chi2/N = 7.7 (KiDS-bright, 15 bins), 6.1 (KiDS-bright, the 7 bins
above 1e-13 m/s^2) and 1.21 (GAMA, 15 bins).  The paper quotes 4.6, 4.0 and 0.8 (Sect. 5.2).  The ratio is
1.5 to 1.7 in all three cases, as if the paper's chi-squared used errors about 25 per cent larger than
the released ones.  Off-diagonal terms do not explain it (largest correlation 0.09).  The released
covariance is used as it is.

## Why no reference theory (reference: null)

The paper's own conclusion for this sample is that "the KiDS-bright data points ... lie systematically
above the MG predictions" and that agreement requires stellar masses higher by 0.2 dex.  Here, with the
shift profiled under its 0.2 dex prior, MOND with a0 from the SPARC train half has chi2 = 29 for 7 points
(best shift +0.14 dex; p = 1e-4): it fails.  With errors 25 per cent larger (see the discrepancy above)
it would have chi2 = 19 (p = 0.008) and pass.  LambdaCDM mock catalogues reproduce the measurement in the paper (MICE, Fig. 5),
but that is a galaxy-formation simulation, not something the standard theory in this suite computes.
So no theory in the suite is expected to pass; the eval is kept as an open, sharp test.  The GAMA
sample (gama-lensing-rar) measures the same relation with larger errors and is passed by MOND.
The two samples overlap on the sky and are not independent.
