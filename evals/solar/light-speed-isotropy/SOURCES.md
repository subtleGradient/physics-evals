# light-speed-isotropy: sources

File: ~/Uploads/35_reference-pdfs-3/1002.1284_Herrmann-rotating-optical-cavity-Lorentz.pdf
(Herrmann et al., "Rotating optical cavity experiment testing Lorentz invariance at the 10^-17
level", Phys. Rev. D 80, 105011 (2009)), Sec. II B "Analysis in the Mansouri-Sexl framework",
p. 7, text extracted with 'pdftotext -layout':

> "In the moving frame an anisotropy of the propagation of light then takes the form
> Delta c/c = (beta + delta - 1/2) v^2/c^2 sin^2(theta) where theta is the angle between the
> direction of the propagation of light and the direction of v."
> "we take the velocity of the laboratory relative to the CMB as the superposition of the solar
> system's velocity v_c = 370 km/s ... and the annual modulation due to Earth's orbit"
> "yields a value of (beta + delta - 1/2) = (4 +- 8) x 10^-12.  This is a factor of 10 more
> stringent as compared to the value of (9.4 +- 8.1) x 10^-11 given by Stanwix et al. [1]."

Both numbers are used: Herrmann et al. (optical resonators, Berlin) and Stanwix et al., PRD 74,
081101 (2006) (cryogenic sapphire microwave oscillators, Perth), the latter as quoted by Herrmann
et al.; the Stanwix paper itself is not in ~/Uploads.  They are independent experiments.

## What is compared

The capability returns (c_par - c_perp)/c for the two-way speed at laboratory speed v relative
to the CMB frame.  With P the published parameter combination and v = 370 km/s
(v^2/c^2 = 1.523e-6) the eval uses (c_par - c_perp)/c = +P v^2/c^2:

    Herrmann 2009:  (6.1 +- 12.2) x 10^-18
    Stanwix 2006:   (143 +- 123) x 10^-18

## Model dependence and judgment calls

* Sign.  The text defines "Delta c/c" without saying which direction is the reference, so the
  sign of the anisotropy is fixed here by the one case where it is known independently.  The
  parameters are deviations from a Galilean transformation (all zero there; special relativity
  has beta = 1/2, delta = 0, p. 7), so the classical ether has P = -1/2; and in a
  classical ether the round trip along the wind, c (1 - v^2/c^2), is slower than across it,
  c sqrt(1 - v^2/c^2), by v^2/(2 c^2).  Hence (c_par - c_perp)/c = +P v^2/c^2.  Read literally
  with Delta c = c(theta) - c(0) the quoted formula would give the opposite sign.  Both results
  are within 1.2 sigma of zero, so the choice matters only for a theory that predicts an
  effect of order 1e-17.
* The published numbers exist only inside a test theory with a preferred frame, taken to be the
  CMB frame.  The raw observable is the modulation of the beat frequency of two orthogonal
  resonators at twice the turntable rate; turning that into a light-speed anisotropy assumes
  the resonator length does not depend on orientation in a compensating way (in the
  Robertson-Mansouri-Sexl framework, rods and clocks are part of the parametrisation).
* Only the 370 km/s motion is used; the 30 km/s annual modulation, which the experiments fit
  together with it, is ignored.
* A more precise experiment, Nagel et al. 2015 (~/Uploads/38_reference-pdfs-4-invalidation-suite/
  1412.6954_...pdf): orientation-dependent Delta nu/nu = (9.2 +- 10.7) x 10^-19 (95 percent), is
  not used because it is not expressed for motion relative to the CMB frame and the geometric
  factor needed to do so is not in the paper.  It would tighten this eval about tenfold.
