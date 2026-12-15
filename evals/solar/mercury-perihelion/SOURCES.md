# mercury-perihelion: sources

## The measurement

File: ~/Uploads/35_reference-pdfs-3/1403.7377_Will-confrontation-GR-experiment.pdf
(C. M. Will, "The Confrontation between General Relativity and Experiment", Living Rev. Relativ. 17 (2014) 4).
Text extracted with 'pdftotext -layout'; numbers read from the text, not typed from memory.

| number | where | what it is |
|---|---|---|
| 42.98 arcsec/century | Sec. 4.2, Eq. (65), p. 45 | coefficient of (2 + 2 gamma - beta)/3 in the predicted rate: the Einstein value for Mercury |
| gamma - 1 = (2.1 +- 2.3) x 10^-5 | Sec. 4.1.2, p. 43 | Cassini Doppler tracking (Bertotti et al. 2003) |
| beta - 1 = (-4.1 +- 7.8) x 10^-5 | Sec. 4.2, p. 45 | "The most recent fits to planetary data include data from the Messenger spacecraft ... Adopting the Cassini bound on gamma a priori, these analyses yield a bound on beta" |

What is compared.  Planetary ephemerides are fitted to ranging data (for Mercury: MESSENGER)
with all Newtonian perturbations and the solar quadrupole moment modelled.  What the fit
constrains through Mercury's orbit is the factor (2 + 2 gamma - beta)/3 multiplying the
Einstein advance (Will Eq. 64).  We therefore take as the measured anomalous advance

    (Einstein value) x [1 + (2 (gamma - 1) - (beta - 1))/3] = (Einstein value) x (1 + 2.8e-5 +- 3.0e-5),

with the two uncertainties added in quadrature (they come from different experiments).  In
arcsec per century this is 42.9823 +- 0.0013.

Cross-check of the uncertainty: Fienga & Minazzoli (arXiv:2303.01821, file
~/Uploads/38_reference-pdfs-4-invalidation-suite/2303.01821_...pdf), Table 10, give 1-sigma
uncertainties on Mercury's perihelion advance of 0.015 to 0.03 mas/yr (1.5 to 3 mas per century)
for recent ephemerides, the same size as the 1.3 mas per century used here.

## Model dependence (please read)

* The central value and error are NOT a direct observation of an angle: they come from a global
  fit of a post-Newtonian ephemeris.  The number is honest as "the fraction of the Einstein
  advance that the fit allows", under the assumption that everything else in the ephemeris
  (the much larger Newtonian N-body perturbations, solar J2 = 2.2e-7) is unchanged.
  A theory that changes planetary perturbations as well is not fully tested by this eval.
* The beta bound adopts the Cassini gamma; we propagate the Cassini uncertainty explicitly.
  The Shapiro-delay eval (shapiro-cassini) uses the same Cassini number, so the two evals are
  correlated through it (it contributes a quarter of this eval's variance).
* The solar-quadrupole term of Eq. (65) is Newtonian and is treated as removed; its uncertainty
  (J2 = (2.2 +- 0.1) x 10^-7, i.e. +- 0.0013 arcsec/century) is comparable to the error above
  and is assumed to be contained in the published beta uncertainty.

## Orbital elements sent to the theory

data/orbit.yaml, written by extract.py: osculating heliocentric elements at J2000.0 from ERFA
'plan94' (Simon et al. 1994 planetary theory; pyerfa wheel in
~/Uploads/25_python-wheels-cp312-linux-x86_64), and GM_sun from astropy.constants (IAU 2015
Resolution B3 nominal value).  With these elements the Einstein value is 42.9811 arcsec/century,
which reproduces Will's 42.98.  The elements are accurate to a few parts in 1e4, which would not
be enough to state the measurement in arcsec to 3e-5; this is why the eval forms the measured
value as (fraction) x (Einstein value for these same elements), so that only the fraction, which
is what was measured, carries information.

## Judgment calls

* The previous provisional version of this eval used 42.98 +- 0.04 typed from memory; replaced.
* One data point.  The noise theory fails it by many orders of magnitude because the error bar
  is 3e-5 of the value.
