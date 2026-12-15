# gpb-frame-dragging: sources

File: ~/Uploads/35_reference-pdfs-3/1105.3456_Gravity-Probe-B-final-results.pdf
(Everitt et al., PRL 106, 221101 (2011)), text extracted with 'pdftotext -layout'.

| number | where |
|---|---|
| geodetic drift rate -6601.8 +- 18.3 mas/yr | abstract; Table II, row "Joint" (r_NS) |
| frame-dragging drift rate -37.2 +- 7.2 mas/yr | abstract; Table II, row "Joint" (r_WE) |
| general-relativity predictions -6606.1 and -39.2 mas/yr | abstract; Table II, last row |
| 1 mas = 4.848 x 10^-9 rad | abstract |
| "642 km polar orbit" | p. 1 |
| total errors 18.3 and 7.2 mas/yr include systematics | Table III |

mu_earth, r_earth: astropy.constants (IAU 2015 Resolution B3 nominal values).

Context from Will 2014 (~/Uploads/35_reference-pdfs-3/1403.7377_...pdf, Sec. 4.4.1, pp. 49-50): "an
almost perfectly circular polar orbit at an altitude of 642 km, with the orbital plane parallel
to the direction of a guide star known as IM Pegasi ... at a declination of 16 degrees"; Will's
round numbers for the predictions are 6630 and 38 mas/yr.  The PPN dependence of the two
effects is Will's Eq. (69) (frame dragging) and Sec. 4.4.2 (geodetic).

## What is compared

The measured drift rates were already corrected by the experimenters for the proper motion of the
guide star and for the geodetic precession due to the Sun (p. 4), so they are the Earth's
effects alone.  The published general-relativity predictions are for the real orbit (not exactly
circular, oblate Earth) and, for frame dragging, for the direction of the guide star.  The sources
do not contain those details, so the eval does not try to reproduce them.  It asks the theory
the idealised question (circular polar orbit at R_earth + 642 km around a spherical Earth) and
scales the published prediction by the ratio of the theory's answer to Schiff's formula for the
same idealised orbit:

    prediction = (published GR value) x (theory's rate) / (Schiff's rate)

  geodetic:        Schiff's rate = (3/2) mu^(3/2) / (c^2 r^(5/2))
  frame dragging:  Schiff's rate = mu j / (2 c^2 r^3)   (orbit average for a polar orbit)

For the idealised orbit Schiff's geodetic rate is 6621.1 mas/yr against the published 6606.1;
the 0.23 percent difference is the orbit detail that the ratio removes (the nominal 642 km is not
the exact mean radius, and the Earth's oblateness lowers the rate).

## Judgment calls

* The ratio construction above.  It is exact for any theory whose rate has the same dependence
  on mu, r (and j) as Schiff's formulas, which includes every metric theory at post-Newtonian
  order.
* Frame dragging: the Earth's spin angular momentum per unit mass is not in the sources.  The
  eval sends the effective value j = 9.396e8 m^2/s, defined so that Schiff's formula at
  R_earth + 642 km gives the published 39.2 mas/yr; it includes the projection factor for the guide
  star.  (As a check, partly from memory: 0.3307 R^2 omega cos(16.8 deg) = 9.39e8 m^2/s, with the moment-of-inertia
  factor 0.3307 and the rotation rate from memory and the guide star's declination from Will 2014.)  Any theory
  whose frame dragging is proportional to j is unaffected by this choice.
* Signs: the published drifts are negative in the experiment's north-south and west-east
  convention; the capability's rates are positive in the sense of the orbital motion and of
  the Earth's rotation.  The ratio construction carries the published sign.
* One data point.  The measurement is only 19 percent precise (5 sigma from zero).  The noise
  theory draws rates log-uniformly over seven decades with either sign; a draw lands within
  1.5 sigma about once in fifty tries, which is this eval's false-pass rate for a blind guess.
