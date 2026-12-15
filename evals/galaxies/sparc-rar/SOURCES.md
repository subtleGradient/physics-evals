# sparc-rar: sources and choices

## Files

All under `~/Uploads/16_datasets-cosmology-galaxies/cosmology/sparc/`:

| file | what | used for |
|---|---|---|
| `SPARC_Lelli2016c.mrt` | Table 1 of Lelli, McGaugh & Schombert 2016 (AJ 152, 157; arXiv:1606.09251): 175 galaxies | quality flag Q, inclination, row order |
| `Rotmod_LTG.zip` | one file per galaxy: Rad [kpc], Vobs, errV, Vgas, Vdisk, Vbul [km/s] (Vdisk, Vbul for M/L = 1; Vgas includes the helium factor 1.33, see note 2 of `MassModels_Lelli2016c.mrt`) | every number in `data/` |
| `RARbins.mrt` | "Data behind Figure 2" of Lelli, McGaugh, Schombert & Pawlowski 2017 (ApJ 836, 152): the published binned relation | a check only |

Paper text: `~/Uploads/12_reference-pdfs-papers-books/reference-pdfs/galaxies-cosmology/1606.09251.pdf`
(read with pdftotext).  The 2017 paper itself is not in Uploads.

## How `data/` is made

`python3 evals/galaxies/sparc-rar/extract.py` (deterministic).

1. Galaxy cuts: quality flag Q < 3 and inclination >= 30 degrees.  Of 175 galaxies 12 have Q = 3 and 10
   more have Inc < 30; 153 remain.  SPARC paper Sect. 3.2: "Galaxies with Q = 3 are not suited for
   detailed dynamical studies ... we provide mass models for face-on galaxies with i < 30 deg but exclude
   them in our analysis ... Our final science sample is made of 153 galaxies."
2. Point cut: errV / Vobs < 0.1 (the cut of Lelli et al. 2017, from memory; validated in step 4).  Points
   with non-positive Newtonian baryonic acceleration would also be dropped; none occur after the cut.
3. Accelerations: g_obs = Vobs^2 / R and g_bar = (Vgas|Vgas| + 0.5 Vdisk|Vdisk| + 0.7 Vbul|Vbul|) / R
   (SPARC paper Eq. 2 in Sect. 3.3, and Sect. 5.1; kpc from astropy).
4. Check: with all 153 galaxies and 14 bins of width 0.214 dex between log g_bar = -11.8 and -8.8 the
   script reproduces `RARbins.mrt`: mean log g_bar within 0.018, mean log g_obs within 0.004 dex, counts
   within 2 per bin (2632 points in the bins against 2630).  The script asserts this.
5. Train half: the galaxies at even (0-based) rows of SPARC Table 1 among the 153: 78 galaxies, 1385
   points, 1356 of them inside the bins.  The odd rows are the test half (sparc-rotation-curves,
   sparc-btfr).  The rule is alphabetical parity, fixed before looking at any result.
6. `points.txt`: log10 g_bar of each of the 1356 points and its bin.  `bins.txt`: per bin the mean log g_bar,
   the mean log g_obs (the 14 data values), point and galaxy counts.  `cov.txt`: covariance of the 14 means.

## Uncertainties

The published table gives the scatter in each bin, not the error of its mean.  The naive error
(scatter / sqrt(N)) is 0.01 to 0.03 dex and is too small: points of one galaxy share its distance,
inclination and mass-to-light ratio.  The covariance is therefore a bootstrap over galaxies (4000
resamples of the 78 galaxies, fixed seed), which gives 0.02 to 0.07 dex per bin and neighbour
correlations of 0.3 to 0.8.  It is multiplied by (n-1)/(n-p-2) = 77/62 = 1.242 so that its inverse is
unbiased for a covariance estimated from n = 78 units in p = 14 dimensions (Hartlap, Simon & Schneider
2007; the formula is quoted from memory).

## Judgment calls

- **Mass-to-light ratios are fixed** at the SPARC population-synthesis values, 0.5 (disc) and 0.7
  (bulge) at 3.6 micron (SPARC paper Sect. 5.1 and Eq. 7), for every theory.  The paper gives the range
  of population-synthesis models as 0.4 to 0.6, i.e. about 0.1 dex on the common normalisation.  That
  common-mode uncertainty is **not** in the covariance of this eval: an acceleration scale fitted here
  is the scale *conditional on* M/L = 0.5, which is also how the literature quotes it.  The last column
  of `bins.txt` lists how far each bin mean would move at fixed g_bar if all stellar masses were
  0.1 dex higher (up to -0.09 dex at the high-acceleration end), so the size of the effect is on
  record.  The test evals carry the common-mode term explicitly.  With the term added here as well, a
  fitted a0 slides along the degeneracy (MOND: from 1.09e-10 to 0.95e-10 m/s^2) without a change in fit
  quality; freezing such a value for the test evals would be arbitrary.
- **Binning** follows the published figure so that the check in step 4 is possible.  The theory is
  asked at every point and its answers are averaged per bin, so the bin width costs no accuracy.
- **Two halves.**  Fitting on half of the galaxies and testing on the other half costs precision
  (for MOND with the rar function, a0 = 1.09 (+0.10, -0.09) e-10 m/s^2 from these 14 bins) and buys a
  real holdout.

## Model dependence

- g_bar is a summary of the observed baryons (3.6 micron light, 21 cm flux), computed with Newton's
  law as a convention.  It does not assume that Newton's law gives the motion.
- Distances enter g_obs as 1/D.  For about half of the galaxies they are Hubble-flow distances with
  H0 = 73 km/s/Mpc and a Virgo-infall correction (SPARC Table 1, note 2), so a 5 per cent change of the
  distance scale moves those g_obs by 0.02 dex.  Not corrected for.
- Inclinations are from kinematic or photometric fits by the original authors.
- Nothing here was obtained by assuming a theory of gravity other than in these conventions.

## Reference

`mond@rar` (one fitted parameter) passes.  The standard theory does not answer: without a
galaxy-formation model LambdaCDM has no function g_obs(g_bar).
