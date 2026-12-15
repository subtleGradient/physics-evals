# hulse-taylor-pulsar: sources

## Where every number comes from

Source file: ~/Uploads/38_reference-pdfs-4-invalidation-suite/1606.02744_Weisberg-Huang-PSR-B1913+16.pdf
(J. M. Weisberg and Y. Huang, ApJ 829, 55, 2016).  data/system.yaml is written by
build_data.py, which holds the transcribed numbers and asserts that each is present in the
pdftotext -layout rendering of the PDF.

| entry in data/system.yaml | published value | where |
|---|---|---|
| Pb_day | 0.322997448918(3) d | Table 2 |
| e | 0.6171340(4) | Table 2 |
| x_s | 2.341776(2) s | Table 2, "x = a1 sin i (s)" |
| omega_dot | 4.226585(4) deg/yr | Table 2, "<omega-dot>" |
| gamma | 4.307(4) ms | Table 2 prints "gamma (ms) 0.004307(4)"; see note 1 |
| pb_dot | -2.398(4)e-12 | Sec. 4.1: "Pb-dot intr = -(2.398 +- 0.004) x 10^-12" = observed -2.423(1)e-12 (Table 2) minus Galactic term -(0.025 +- 0.004)e-12 (Eq. 15) |
| shapiro_s | 0.68 (+0.10, -0.06) | Table 2, Damour-Deruelle parametrization |
| shapiro_r | 9.6 (+2.7, -3.5) microseconds | Table 2, Damour-Deruelle parametrization |
| gm_sun_nominal_m3_s2 | 1.3271244e20 m^3 s^-2 | IAU 2015 nominal value as quoted in Kramer et al. 2021 (arXiv:2112.06795), footnote to Eqs. (36)-(37): "1.3271244 x 10^26 cm^3 s^-2".  Only converts the fitted masses to solar units for the report; the score does not depend on it. |

Unit conversions in ../_tools/pk.py: 1 d = 86400 s; 1 yr = 365.25 d (Julian year, the pulsar-timing
convention); degrees to radians.  Nothing is typed from memory.

Notes
1. The header of Table 2 says "gamma (ms)" but the printed number 0.004307(4) is in seconds:
   4.307 ms.  Only that reading reproduces the masses quoted in the abstract (1.438 and 1.390
   solar masses from omega-dot and gamma); the eval's own fit returns exactly those masses.
2. delta_theta (4.0(25)e-6 in Table 2) is NOT used: the authors state that the observed value is
   biased by an aberration term that cannot yet be determined (their Eq. 9 and Sec. 4.3).
   x-dot and e-dot are not post-Keplerian predictions of point-mass gravity and are not used.
3. The periastron advance is used as observed; the authors do not subtract the spin-orbit
   (Lense-Thirring) contribution of the pulsar's rotation.  Scaling the double-pulsar value
   (Kramer et al. 2021, Eq. 17) by spin frequency and orbital velocity suggests a relative size
   of order 1e-5 (the eval author's estimate, not a published number), which is larger than the
   quoted error of omega-dot (1e-6).  It does not matter for this eval: omega-dot and gamma only
   fix the two masses, and a 1e-5 shift of the masses moves the predicted orbital decay by
   about 2e-5 of itself, a hundred times less than its measurement error.

## How the score is formed (judgment calls)

* Five observables, two unknown masses.  The eval minimises chi-squared over the two masses for
  every theory in the same way (grid, then Levenberg-Marquardt; ../_tools/pk.py) and reports
  them in Score.info.  They are eval-owned nuisance parameters: k_nuisance = 2, so 3 degrees of
  freedom remain.  They are not counted as theory parameters.
* Asymmetric errors (s, r) are scored with a split normal.  The authors say s and r are "highly
  covariant"; they publish no covariance, so the eval treats them as independent.  With errors
  of 10-30 per cent they carry little weight next to omega-dot, gamma and Pb-dot.
* The three precise observables leave one real test (the orbital decay, 0.17 per cent); s and r
  add two weak consistency checks.

## Model dependence

* The post-Keplerian numbers are fitted with the Damour-Deruelle timing formula, which does not
  assume general relativity.
* The Galactic correction to Pb-dot is computed by the authors from the Galactic rotation curve
  (R0 = 8.34 +- 0.16 kpc, Theta0 = 240 +- 8 km/s), the pulsar distance and its proper motion.  It
  is Newtonian kinematics, 1 per cent of the effect, and its uncertainty dominates the error of
  the intrinsic Pb-dot.
