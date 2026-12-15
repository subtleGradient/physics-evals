# alpha1-lunar-laser-ranging: sources

Files (text extracted with `pdftotext -layout`; nothing typed from memory):

* ~/Uploads/35_reference-pdfs-3/1403.7377_Will-confrontation-GR-experiment.pdf
* ~/Uploads/38_reference-pdfs-4-invalidation-suite/0801.1547_Jacobson-Einstein-aether-status-report.pdf
* ~/Uploads/38_reference-pdfs-4-invalidation-suite/1802.04303_Oost-Mukohyama-Wang-Einstein-aether-GW170817.pdf

| number | where |
|---|---|
| L = 10^-4 | Will 2014, Table 4 "Current limits on the PPN parameters", p. 44: row `α1   orbital polarization   10−4   Lunar laser ranging` |
| same | Jacobson 2008, Sec. 2, p. 4: "Observations currently impose the strong constraints α1 ≲ 10−4 and α2 ≲ 4 × 10−7 [19]" |
| same | Oost, Mukohyama & Wang 2018, Eq. (1.2), p. 1: "using lunar laser ranging and solar alignment with the ecliptic, Solar System observations constrain these parameters to very small values [15], \|α1\| ≤ 10−4, \|α2\| ≤ 10−7" |

## What is compared

The capability `gravity.ppn` (spec/capabilities.d/solar.yaml) has no inputs and returns the
theory's post-Newtonian parameters in Will's notation.  This eval scores `alpha1` alone:

    chi2 = (alpha1 / sigma)^2,   sigma = L / z = 1.0e-4 / 1.960 = 5.1e-5

with L the published limit and z the two-sided Gaussian quantile of the confidence level
(not stated in the sources for this bound; 95 per cent is assumed, see below).
It is a **null test**: the published result is "no effect seen", the data point is zero,
and a theory passes (p >= 0.001, |alpha1| < 3.29 sigma = 1.7e-4)
when its alpha1 is not much larger than the limit.

## Model dependence and judgment calls

* **Confidence level not stated.**  Will's Table 4 gives "limits" without a confidence level, and
  neither Jacobson nor Oost et al. adds one.  The eval takes the limit as a two-sided 95 per cent
  bound (sigma = L/1.96), the level Oost et al. quote for the pulsar bounds two pages later
  (Eq. 3.8).  Read as a 1 sigma error instead, the eval would be twice as loose; read as 3 sigma,
  1.5 times tighter.  Only a theory with |alpha1| between about 1e-4 and 3e-4 is affected.
* **The number is a round order of magnitude** ("10^-4"), a review's summary of a fit of the
  lunar orbit.  Will's Table 4 gives no reference for this row and the original analysis is not
  in ~/Uploads.
  The later ranging analysis in ~/Uploads (Biskupek et al. 2021, 2012.12032) does not fit alpha1.
* **Model dependence.**  alpha1 is not an observable: it is a parameter of the post-Newtonian
  framework (a metric theory, slow motion, weak field), and the bound assumes that the
  preferred frame is the rest frame of the cosmic microwave background, through which the solar
  system moves at about 370 km/s (the speed quoted by Herrmann et al. 2009 and used in
  evals/solar/light-speed-isotropy).  A theory whose preferred frame moves with the solar system
  (a medium dragged along by the Sun or the Galaxy, say) is not constrained by this measurement,
  and such a theory should say so by answering the observable, not `gravity.ppn`.  No capability
  for the raw observable (the amplitude of the range oscillation at the relevant period) exists
  yet; it would be the theory-agnostic version of this eval.
* Weak-field test: Earth and Moon have negligible self-gravity, so this is a bound on the
  post-Newtonian alpha1 itself (compare `alpha1-binary-pulsar`).
* One data point.  The noise range of the capability for alpha1 is uniform in [-1, 1]: a
  theory with an unsuppressed preferred-frame effect of order one misses by four to
  five decades.
