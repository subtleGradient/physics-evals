# Sources: cmb-acoustic-scale

## Data

`data/theta_star.csv`: one row, 100 theta_* = 1.04109 +- 0.00030.

- **File**: `~/Uploads/35_reference-pdfs-3/1807.06209_Planck2018-VI-cosmological-parameters.pdf`
  (Planck Collaboration, "Planck 2018 results. VI. Cosmological parameters", A&A 641 (2020)
  A6, arXiv:1807.06209), Sec. 3.1 "Acoustic scale", **Eq. (9)**:
  "100 theta_* = 1.04109 +- 0.00030 (68 %, TT,TE,EE+lowE)".  The same number is in Table 2,
  column TT,TE,EE+lowE, row "100 theta_*".
- **Extraction**: `python3 evals/cosmology/cmb-acoustic-scale/extract.py` runs
  `pdftotext -layout` on the PDF, finds the line of Eq. (9) by regular expression and
  asserts the two numbers.  Nothing is typed from memory.
- **Why the TT,TE,EE+lowE value** and not the one with CMB lensing (1.04110 +- 0.00031): it
  uses the primary anisotropies only.  The two agree to 0.001%.

## What the number is

theta_* = r_*/D_M: the comoving sound horizon at photon decoupling over the comoving
angular-diameter distance to it (Planck 2018 VI, Sec. 3.1).  It is the angle that fixes the
spacing of the acoustic peaks, which Planck resolves in temperature and polarisation.

## Model dependence of the "measurement"

theta_* is not read off the sky directly.  It is a parameter of the fit of the base-LambdaCDM
model to the Planck spectra.  The paper states that it is "measured very robustly and almost
independently of the cosmological model" and that it is stable in the usual extensions
(abstract and Sec. 3.1), because it is fixed by peak positions.  That robustness has been
shown for models with standard pre-recombination physics.  A theory in which the peaks are
not acoustic oscillations of a photon-baryon plasma cannot use this number and should decline
the capability (no adapter provides it).

## Why this and not the compressed "distance priors"

The usual compression of Planck for expansion-history work is (R, l_A, omega_b), for example
Chen, Huang and Wang 2019 (arXiv:1808.05724,
`~/Uploads/35_reference-pdfs-3/1808.05724_Chen-Huang-Wang-Planck2018-distance-priors.pdf`).
Those are not used: l_A there is computed from the Planck chains with a specific approximate
recipe for r_s (their Eqs. 3-6, radiation density through z_eq = 2.5e4 Omega_m h^2
(T/2.7 K)^-4).  Re-evaluating that recipe at the Planck best fit reproduces their
l_A = 301.45 and R = 1.7503; integrating with the exact photon and neutrino densities gives
l_A = 302.0, six of their standard deviations away.  A theory would be graded on following
the recipe.  R in addition needs "Omega_m", which not every theory has.  theta_* is Planck's
own number and has a one-line definition.

## Role and what the test can and cannot see

Test.  Parameters come from sn-pantheon-plus and bao-sdss (z < 2.4).  The harness adds the
uncertainty of those parameters to the data covariance (linear propagation), which for flat
LambdaCDM is about 0.4% in theta_*, more than ten times the Planck error.  So the eval asks:
does a theory fitted to the late universe land within its own parameter uncertainty of the
observed acoustic scale at z = 1090?  Flat LambdaCDM predicts 100 theta_* = 1.0414 from the
train fit, 0.03% from the observed value.  The test cannot see differences below the
propagated uncertainty; making it sharper needs the CMB as a train eval and a theory code
accurate to 0.03% (recombination, massive neutrinos), which the standard theory here is not
(it is accurate to about 0.1%; see theories/standard/cap_cosmology.py).

## Units

Radians x 100, dimensionless; no conversion.
