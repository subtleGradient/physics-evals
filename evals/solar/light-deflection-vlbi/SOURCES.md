# light-deflection-vlbi: sources

File: ~/Uploads/35_reference-pdfs-3/1403.7377_Will-confrontation-GR-experiment.pdf
(C. M. Will, Living Rev. Relativ. 17 (2014) 4), Sec. 4.1.1 "The deflection of light", p. 41,
text extracted with 'pdftotext -layout'.  The original papers are not in ~/Uploads; the
numbers are Will's quotations of them.

| data point | text in Will 2014 | original |
|---|---|---|
| gamma - 1 = (-8 +- 34) x 10^-4 | "A 1995 VLBI measurement using 3C273 and 3C279 yielded ..." | Lebach et al., PRL 75, 1439 (1995) |
| gamma - 1 = (-2 +- 3) x 10^-4 | "a 2009 measurement using the VLBA targeting the same two quasars plus two other nearby radio sources yielded ..." | Fomalont et al., ApJ 699, 1395 (2009) |
| gamma - 1 = (-1.6 +- 1.5) x 10^-4 | "A 2009 analysis that incorporated data through 2008 yielded ..." | Lambert & Le Poncin-Lafitte, A&A 499, 331 (2009) |

mu_sun and r_sun: IAU 2015 Resolution B3 nominal values as shipped in astropy.constants
(astropy 8.0.3 wheel in ~/Uploads/25_python-wheels-cp312-linux-x86_64).

## What is compared

Each analysis fits measured changes of the apparent positions of radio sources with the
post-Newtonian deflection pattern multiplied by one free scale factor, (1 + gamma)/2
(Will Eq. 61).  The eval asks the theory for the deflection of a ray at the solar limb
(b = R_sun, source and observer far away) and compares it with

    (1 + gamma)/2 x 4 mu/(c^2 R_sun) = (1 + gamma)/2 x 1.7512 arcsec.

## Model dependence and judgment calls

* The published number is a scale factor on a deflection law of the form 1/b (more exactly on
  the PPN pattern over the sky), not an angle measured at the limb.  Quoting it "at the limb"
  is the usual convention.  A theory whose deflection does not fall as 1/b is tested here only
  at b = R_sun.  The geodetic-VLBI analysis gets most of its weight from elongations of tens of
  degrees, where the observer is not far away compared with b.
* Coronal plasma refraction was removed by the observers (dual-frequency observations).
* Not used: the 2004 geodetic-VLBI analysis ((1 + gamma)/2 = 0.99992 +- 0.00023, Shapiro et al.),
  because the 2009 analysis uses a superset of the same observations; Hipparcos ("0.3 percent",
  no central value in the source); the 2 x 10^-4 of Will's Table 4 (a summary of the above).
* The three analyses used are treated as independent (different observations and instruments).
