# Sources: cosmic-chronometers

## Data

`data/cc_hz.csv`: 15 rows, columns z, H_km_s_Mpc, errH_km_s_Mpc, reference.
`data/cc_cov.txt`: 15 x 15 covariance in (km/s/Mpc)^2.

- **Files** (M. Moresco's public repository "CCcovariance"):
  - `~/Uploads/22_cosmic-chronometers-covariance/CCcovariance/data/HzTable_MM_BC03.dat`
    (sha256 32ce92caf251cb60...; columns z, Hz, errHz, stat_contr, met_contr, reference)
  - `~/Uploads/22_cosmic-chronometers-covariance/CCcovariance/data/data_MM20.dat`
    (sha256 577ac2f346e346fe...; columns z, IMF, stlib, mod, mod_ooo in percent of H)
  - recipe: `~/Uploads/22_cosmic-chronometers-covariance/CCcovariance/examples/CC_covariance.ipynb`
- **Papers**: measurements: Moresco et al., JCAP 08 (2012) 006; Moresco, MNRAS 450 (2015) L16;
  Moresco et al., JCAP 05 (2016) 014.  Covariance: Moresco et al., ApJ 898 (2020) 82,
  arXiv:2003.07362 (`~/Uploads/35_reference-pdfs-3/2003.07362_Moresco-cosmic-chronometers-covariance.pdf`).
- **Extraction**: `python3 evals/cosmology/cosmic-chronometers/extract.py`.  Nothing is typed by hand.
- **Covariance**, exactly as in the notebook (cell "Estimate full CC covariance matrix"):
  Cov = diag(errHz^2) + Cov_IMF + Cov_SPS(odd one out), with
  Cov_X[i,j] = H_i x_i H_j x_j and x = np.interp(z, zmod, column)/100.  The stellar-library
  column and the full SPS-model column of data_MM20.dat are not added, following the notebook
  (the odd-one-out SPS column is the recommended, less conservative estimate).
- **Selection**: all 15 rows of the BC03 table (the table built with Bruzual-Charlot 2003
  stellar population models, the one the notebooks use).  The alternative table
  HzTable_MM_M11.dat (Maraston-Stromback 2011 models) is not used; the difference between the
  two is what the systematic covariance is meant to cover.  Other chronometer measurements in
  the literature (Simon 2005, Stern 2010, Zhang 2014, Ratsimbazafy 2017, Borghi 2022) are not in
  ~/Uploads with a covariance and are not included.

## Model dependence of the "measurement"

H(z) = -(1+z)^-1 dz/dt is obtained from the difference in age of passively evolving galaxies
between neighbouring redshift bins, with ages inferred from the 4000 Angstrom break through
stellar population synthesis models.  No cosmological model enters, which is the point of the
method; stellar physics does (metallicity, star-formation history, IMF, SPS model), and that is
what the covariance describes.  The method assumes the galaxies' clocks tick at the cosmic
time rate of comoving observers.

## Role

Test.  This is the only eval in the domain that is sensitive to H0 in absolute units.  For
the standard theory H0 is fixed beforehand by bao-sdss through the predicted sound horizon;
theories that declare H0 as a free number have it fitted here, and the results say so
("fitted on test").

## Units

The capability `cosmology.hubble_rate` answers in s^-1.  The eval multiplies by
3.0856775814913673e19 km/Mpc (IAU parsec, exact by definition of the au) and compares in
km/s/Mpc.
