# gravitational-redshift: sources

Text extracted with 'pdftotext' (plain and -layout) from the files below.

## Galileo satellites 5 and 6 (GSAT0201 "Doresa", GSAT0202 "Milena")

File: ~/Uploads/35_reference-pdfs-3/1812.03711_Delva-Galileo-gravitational-redshift.pdf
(Delva et al., PRL 121, 231101 (2018)).

| number | where |
|---|---|
| alpha = (0.19 +- 2.48) x 10^-5 (1 sigma, statistical and systematic combined) | abstract; conclusion, p. 5 |
| e = 0.162 | introduction, p. 2: "with their large eccentricity (e = 0.162)" |
| 8500 km | introduction, p. 2: "each satellite climbing and falling some 8500 km twice per day" |
| definition z = (1 + alpha) dU/c^2 for stationary clocks | Eq. (1) |

The semi-major axis is not printed in the paper.  The eval uses a = 8500 km/(2e) = 26 235 km,
so perigee and apogee radii are 21 985 km and 30 485 km.  (From memory the true semi-major
axis is about 27 977 km; the difference changes the size of the effect by 6 percent but not
the comparison, because the measured value is formed as (1 + alpha) times the Newtonian
potential difference between the same two radii that are sent to the theory.)

Cross-check, NOT used as a second data point because it analyses the same clocks:
~/Uploads/35_reference-pdfs-3/1812.09161_Herrmann-Galileo-gravitational-redshift.pdf
(Herrmann et al., PRL 121, 231102 (2018)): alpha_rs = (4.5 +- 3.1) x 10^-5 for the
gravitational part alone (p. 5).

## Gravity Probe A (1976)

* Delva et al. (same file), introduction: "reached an uncertainty of |alpha| <= 1.4 x 10^-4 [14]".
  Will 2014 (~/Uploads/35_reference-pdfs-3/1403.7377_...pdf, Sec. 2.1.3, p. 14) quotes the same
  experiment as "|alpha| < 2 x 10^-4"; Herrmann et al. quote "alpha_rs < 1.4 x 10^-4".
* No central value is given in any of the three.  The eval uses alpha = 0 +- 1.4 x 10^-4.
* Altitude: Will 2014, p. 14: "flown on a rocket to an altitude of about 10,000 km".  The eval
  compares the ground (r = R_earth) with r = R_earth + 10 000 km.

mu_earth, r_earth: astropy.constants (IAU 2015 Resolution B3 nominal values).

## What is compared

The theory is asked for the fractional rate difference between static clocks at (r1, r2).  The
measured value is (1 + alpha) x mu/c^2 x (1/r1 - 1/r2), which is how the experiments define alpha.

## Model dependence and judgment calls

* The satellites and the rocket move.  The experiments fit the total relativistic frequency
  modulation, gravitational redshift plus second-order Doppler shift, and attribute any deviation
  to the gravitational part (Delva Eq. 5), taking special-relativistic time dilation as given.
  The eval therefore asks only the static question.  A theory whose time dilation also deviates
  is not tested consistently here (see time-dilation-ives-stilwell for that question).
* The Earth's oblateness and the tidal potentials of the Sun and Moon were modelled by the
  experiments; the eval uses a point-mass Earth, which only sets the scale of dU.
* A bound turned into a Gaussian centred on zero (Gravity Probe A): the convention of this suite.
