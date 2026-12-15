# eht-shadows: sources

## Where every number comes from

check_sources.py asserts that each number below is present in the pdftotext -layout rendering of
the PDF it is attributed to.

M87*: ~/Uploads/38_reference-pdfs-4-invalidation-suite/1906.11243_EHT-M87-paper-VI-shadow-mass.pdf
(EHT Collaboration, ApJL 875, L6, 2019)

| number | value | where |
|---|---|---|
| delta, stellar-dynamics prior | -0.01 +- 0.17 | Sec. 9.5 (text below Eq. 31, Fig. 21) |
| delta, gas-dynamics prior (NOT used) | 0.78 +- 0.3 | same sentence |
| theta_dyn, stellar dynamics | 3.62 (+0.60, -0.34) microarcsec | Table 9 (Appendix I), Gebhardt et al. 2011 |
| theta_dyn, gas dynamics (NOT used) | 2.05 (+0.48, -0.16) microarcsec | Table 9, Walsh et al. 2013 |
| distance | 16.8 (+0.8, -0.7) Mpc | Sec. 8 |

Sgr A*: ~/Uploads/35_reference-pdfs-3/2311.09484_EHT-SgrA-paper-VI-black-hole-metric.pdf
(EHT Collaboration, ApJL 930, L17, 2022)

| number | value | where |
|---|---|---|
| delta, VLTI prior | -0.08 (+0.09, -0.09) | Table 2, row eht-imaging / VLT(I), column GRMHD; repeated in Sec. 5 |
| delta, Keck prior | -0.04 (+0.09, -0.10) | Table 2, row eht-imaging / Keck, column GRMHD; repeated in Sec. 5 |
| theta_g VLTI, Keck | 5.125 +- 0.009 +- 0.020 and 4.92 +- 0.03 +- 0.01 microarcsec | Sec. 2 |
| R0 VLTI, Keck | 8277 +- 9 +- 33 pc and 7935 +- 50 +- 32 pc | Sec. 2 |
| definition of delta | d_sh = (1 + delta) 6 sqrt(3) theta_g | Eq. (1) |

The reading of the M87* delta as a fractional deviation of the shadow size from the
Schwarzschild value follows Psaltis et al. 2020
(~/Uploads/38_reference-pdfs-4-invalidation-suite/2010.01055_Psaltis-M87-shadow-GR-test.pdf:
"consistent (to within ~17% at the 68-percentile level) with the predicted size").

theta_dyn and the distance are used only to form the gravitational parameter
mu = theta_dyn D c^2 that is handed to the theory (6.1e9 and 4.1e6 solar masses); a scale-free
theory does not use it.  Unit constants (au, pc, c) are exact by definition.
Nothing is typed from memory.

## How the data vector is formed (judgment calls)

* Datum per object: shadow diameter / (G M / c^2) = 6 sqrt(3) (1 + delta).
  M87*: 10.29 +- 1.77.  Sgr A*: 9.77 +- 0.98.
* Sgr A* has two priors on the mass-to-distance ratio (VLTI and Keck stellar orbits, which
  differ by 4 per cent, more than their quoted errors) applied to the same EHT image.  They are
  not independent, so the eval uses one point: the mean delta (-0.06), the mean of the
  published errors (0.0925), and half the VLTI-Keck difference (0.02) added in quadrature.
* Asymmetric errors are symmetrised by averaging the two sides.
* Of the 24 entries of the Sgr A* Table 2 (four imaging methods, two priors, three
  calibrations) the eval uses the two the paper itself calls fiducial (eht-imaging, GRMHD
  calibration).  The other entries range from -0.17 to -0.02.
* M87* has two dynamical mass measurements that disagree by a factor 1.8.  The EHT result
  agrees with the stellar-dynamics one; with the gas-dynamics prior delta would be 0.78 +- 0.3
  (the Schwarzschild value would be 2.6 sigma low).  The eval follows the paper and uses the
  stellar-dynamics prior.  This is the weakest point of the M87* datum: the "independent" mass
  was chosen after seeing which one agreed.  Sgr A* has no such ambiguity.

## Model dependence (plainly)

EHT does not image the shadow edge.  It measures the diameter of the bright emission ring and
divides by a calibration factor (ring diameter over shadow diameter) obtained from synthetic
images of simulated accretion flows.  For M87* the simulations are general-relativistic
magnetohydrodynamics in the Kerr metric; the calibration error is included in the 17 per cent.
For Sgr A* the paper also calibrates with analytic models in Kerr and in non-Kerr metrics; the
three calibrations agree within 0.03 in delta.  So the datum is "the shadow size that a Kerr-like
accretion flow would need to produce the observed ring".  A theory whose accretion flow or
emission region differs strongly from those models is not fairly tested by this number.
Spin and inclination are unknown.  Kerr shadows have mean diameters between 9.6 and 10.4 G M / c^2
depending on spin and inclination (M87 paper, Sec. 1 and below Eq. 27), against 10.39 for no
spin; the published errors include that spread, which is why the capability asks only for the
non-rotating value.

## Route for theories that supply only a static metric

pe/adapters/strong.py derives gravity.shadow.diameter from gravity.static_metric by minimising
(1 + dC) r^2 / (1 + dA) over r (the photon sphere), assuming light follows null geodesics of
that metric and that the metric can be trusted at a few gravitational radii.
