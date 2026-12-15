# shapiro-cassini: sources

File: ~/Uploads/35_reference-pdfs-3/1403.7377_Will-confrontation-GR-experiment.pdf
(C. M. Will, Living Rev. Relativ. 17 (2014) 4), Sec. 4.1.2 "The time delay of light", p. 43,
text extracted with 'pdftotext -layout':

> "A significant improvement was reported in 2003 from Doppler tracking of the Cassini spacecraft
> while it was on its way to Saturn [38], with a result gamma - 1 = (2.1 +- 2.3) x 10^-5. ... with
> the spacecraft at 8.43 astronomical units from the Sun, the distance of closest approach of the
> radar signals to the Sun was only 1.6 R_sun."

The original paper (Bertotti, Iess & Tortora, Nature 425, 374 (2003)) is not in ~/Uploads.
mu_sun, r_sun, au: astropy.constants (IAU nominal values; astropy 8.0.3 wheel in
~/Uploads/25_python-wheels-cp312-linux-x86_64).

## What is compared

Cassini measured the fractional frequency shift of a two-way radio link during the solar
conjunction, which is the time derivative of the gravitational delay as the impact parameter
b changed from day to day.  What that determines is how the delay depends on b; a constant
offset of the delay is not observable (Will, p. 43: "one does not have access to a 'Newtonian'
signal against which to compare").  The result is published as the factor (1 + gamma)/2 on
the post-Newtonian delay model, Will Eq. (62).

The eval asks the theory for the one-way delay at six impact parameters, b = 1.6 R_sun x 2^k
(k = 0..5, from 1.6 to 51 solar radii), with the emitter at 1 au and the receiver at 8.43 au,
and takes the least-squares slope of the delay against ln b.  In general relativity the slope
is -4 mu/c^3 = -19.7 microseconds per e-fold (one way).  The measured value is that slope,
computed from Will's Eq. (62) with gamma = 1 on the same six points, times
(1 + gamma)/2 = 1 + (1.05 +- 1.15) x 10^-5.

## Model dependence and judgment calls

* The range of impact parameters covered by the real experiment is not given in the source.
  1.6 to 51 R_sun corresponds to roughly the 30 days around conjunction (from memory of the
  original paper: 6 June to 7 July 2002); the eval result depends on the range only for a
  theory whose delay is not logarithmic in b.  Marked as a judgment call, not as data.
* The Earth's distance is taken as 1 au.  It changes the slope by less than 1e-6 of itself
  and cancels between the measured value and the prediction.
* The published gamma comes from a fit of a full relativistic orbit and signal model; the
  coronal plasma delay was removed with the multi-frequency link.  The eval assumes that only
  the logarithmic term matters, as the source states.
* The same Cassini number enters the measured value of mercury-perihelion (see there).
* One data point with a relative error of 1.2e-5.
