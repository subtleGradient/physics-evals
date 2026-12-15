# planetary-perihelia: sources

File: ~/Uploads/38_reference-pdfs-4-invalidation-suite/2303.01821_Fienga-Minazzoli-gravity-tests-planetary-ephemerides.pdf
(A. Fienga and O. Minazzoli, "Testing theories of gravity with planetary ephemerides",
Living Rev. Relativ. 27 (2024) 1), Table 10, p. 117, text extracted with 'pdftotext -layout':

> "Table 10  1-sigma uncertainties (mas/yr) on the perihelion advance per orbit as extracted from
> (Pitjeva and Pitjev, 2013) using a full fit of the advances and of the associated ephemeris,
> from (Fienga et al., 2018) and (Fienga et al., 2011b) with fixed values of the maximum advances
> and from (Park et al., 2017)."

| planet | Pitjeva & Pitjev 2013 (used) | Fienga et al. 2011b (not used) |
|---|---|---|
| Mercury | 0.03 (not used: own eval) | 0.006 |
| Venus | 0.016 | 0.015 |
| Earth | 0.0019 | 0.009 |
| Mars | 0.00037 | 0.0015 |
| Jupiter | 0.28 | 0.42 |
| Saturn | 0.0047 | 0.0065 |

(mas/yr; multiplied by 100 for mas per century.)  The Pitjeva & Pitjev column is used because
it comes from an actual fit of the extra advances; the other column gives the largest advances
that leave the residuals acceptable.  The original paper (MNRAS 432, 3431) is not in ~/Uploads.

Orbital elements: data/orbit.yaml, a copy of ../mercury-perihelion/data/orbit.yaml (ERFA plan94,
Simon et al. 1994; GM_sun from astropy.constants).  "Earth" is the Earth-Moon barycentre.

## What is compared

An ephemeris built on general-relativistic (first post-Newtonian) equations of motion is fitted
to the observations together with one extra secular perihelion advance per planet.  The fitted
extras are consistent with zero.  The eval therefore takes as the measured anomalous advance of
each planet

    (Einstein value for the eval's elements) + (0 +- sigma),

in mas per century: Venus 8625.1 +- 1.6, Earth 3838.7 +- 0.19, Mars 1350.7 +- 0.037,
Jupiter 62.2 +- 28, Saturn 13.62 +- 0.47.

## Model dependence (please read)

* **The central values are general relativity's by construction.**  The source gives only the
  uncertainties; the fitted extras themselves are not in ~/Uploads.  (From memory of the original
  table, not used: they lie within about two sigma of zero, the largest being Jupiter's.)  The
  reference theory therefore scores chi-squared = 0 here, which says nothing about it; the eval
  is informative only about theories that predict a different advance.  This follows the suite's
  convention for published bounds (Gaussian centred on the null value).
* The extras are defined relative to one particular ephemeris model.  Fienga & Minazzoli warn
  (Sec. 5.3) that comparing a theory's perihelion advance with such derived quantities, instead
  of refitting the whole ephemeris in that theory, "yield[s] unrealistic constraints" when the
  theory also changes other parts of the dynamics, because parameters of the fit (masses,
  initial conditions) can absorb part of an effect.  Treat failures by small margins accordingly.
* The five uncertainties are treated as independent; the correlations of the fit are not given.
* The elements are good to a few parts in 1e4; as in mercury-perihelion they enter the measured
  value and the prediction identically.
