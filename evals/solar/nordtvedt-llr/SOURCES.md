# nordtvedt-llr: sources

File: ~/Uploads/38_reference-pdfs-4-invalidation-suite/gr-qc_0411113_Williams-Turyshev-Boggs-lunar-laser-ranging.pdf
(Williams, Turyshev & Boggs, PRL 93, 261101 (2004)), text extracted with 'pdftotext -layout'.

| number | where |
|---|---|
| [(M_G/M_I)_e - (M_G/M_I)_m]_EP = (-1.0 +- 1.4) x 10^-13 | Eq. (5): the raw lunar-ranging result, composition and self-energy together |
| laboratory test of the composition part, (1.0 +- 1.4) x 10^-13 | Sec. B (University of Washington experiment with Earth-like and Moon-like test bodies) |
| [(M_G/M_I)_e - (M_G/M_I)_m]_SEP = (-2.0 +- 2.0) x 10^-13 | Eq. (6): the two combined; **the data point** |
| (U_e/M_e c^2) - (U_m/M_m c^2) = -4.45 x 10^-10 | Eq. (3) |

File: ~/Uploads/35_reference-pdfs-3/1403.7377_Will-confrontation-GR-experiment.pdf, Sec. 4.3.1, p. 46:
self-energy fractions "4.6 x 10^-10 for the Earth, 0.2 x 10^-10 for the Moon".  The eval sends
s_moon = -0.2e-10 and s_earth = s_moon - 4.45e-10.

## What is compared

The acceleration of a body towards the Sun is proportional to M_G/M_I, so the difference of the
two ratios is the fractional difference of the accelerations, which is what the capability returns.

## Model dependence and judgment calls

* The data point is not raw: it is the lunar-ranging fit (a full relativistic ephemeris of the
  Moon; the signal is a 29.53-day range oscillation of 13 m per unit eta) minus a laboratory
  measurement that removes the composition difference of Earth and Moon.  Both steps are the
  experimenters'.  The self-energy fractions are Newtonian estimates from Earth and Moon models.
* Newer ranging analyses are more precise, for example Biskupek, Mueller & Torre 2021
  (~/Uploads/35_reference-pdfs-3/2012.12032_...pdf): Delta(m_g/m_i) = (-2.1 +- 2.4) x 10^-14.
  They are not used because that number is the total (composition plus self-energy), the data
  overlap with the 2004 analysis, and no matching composition test for Earth-like and Moon-like
  bodies at the 1e-14 level is among the sources.  Using it under the assumption "no
  cancellation" would tighten this eval by a factor of eight.
* One data point.  The noise range of the capability is 1e-12 to 1e-7 (a strong-equivalence
  violation of order unity gives 4e-10); the error bar is 2e-13.
