# alpha2-solar-spin-alignment: sources

Files (text extracted with `pdftotext -layout`; nothing typed from memory):

* ~/Uploads/38_reference-pdfs-4-invalidation-suite/0801.1547_Jacobson-Einstein-aether-status-report.pdf
* ~/Uploads/38_reference-pdfs-4-invalidation-suite/1802.04303_Oost-Mukohyama-Wang-Einstein-aether-GW170817.pdf
* ~/Uploads/35_reference-pdfs-3/1403.7377_Will-confrontation-GR-experiment.pdf

| number | where |
|---|---|
| L = 4 x 10^-7 | Jacobson 2008, Sec. 2, p. 4: "Observations currently impose the strong constraints α1 ≲ 10−4 and α2 ≲ 4 × 10−7 [19]" ([19]: Will, Living Rev. Relativ. 9 (2006) 3) |
| method | Will 2014, Sec. 4.3.2, pp. 47-48: "anomalous torques on the Sun that would cause its spin axis to be randomly oriented relative to the ecliptic"; "(in the case of α2) from limiting the effects of any anomalous torque on the spinning Sun over the age of the solar system" |
| not used: 10^-7 | Oost, Mukohyama & Wang 2018, Eq. (1.2), p. 1: "using lunar laser ranging and solar alignment with the ecliptic ... \|α1\| ≤ 10−4, \|α2\| ≤ 10−7" |

## What is compared

The capability `gravity.ppn` (spec/capabilities.d/solar.yaml) has no inputs and returns the
theory's post-Newtonian parameters in Will's notation.  This eval scores `alpha2` alone:

    chi2 = (alpha2 / sigma)^2,   sigma = L / z = 4.0e-7 / 1.960 = 2.0e-7

with L the published limit and z the two-sided Gaussian quantile of the confidence level
(not stated in the sources for this bound; 95 per cent is assumed, see below).
It is a **null test**: the published result is "no effect seen", the data point is zero,
and a theory passes (p >= 0.001, |alpha2| < 3.29 sigma = 6.7e-7)
when its alpha2 is not much larger than the limit.

## Model dependence and judgment calls

* **Two sources, two numbers** (4 x 10^-7 and 10^-7) for the same argument.  Will's 2014 review,
  the one in ~/Uploads, no longer lists the solar bound in its Table 4 (the pulsar bound replaced
  it), so the number is taken from Jacobson, who cites the 2006 edition.  The weaker, more
  specific number is used.
* **Confidence level not stated**; two-sided 95 per cent assumed (sigma = L/1.96), as for the
  other bounds in this domain.
* **This is an argument, not a measurement with an error bar.**  It assumes that the Sun's spin
  was aligned with the orbital angular momentum of the planets when the solar system formed,
  that the Sun has moved through the preferred frame at a speed like today's for the age of the
  solar system, and that nothing else re-aligned the axis.  A reader who does not grant these should
  ignore this eval and use `alpha2-millisecond-pulsars`, which is 200 times tighter anyway.
* Weak-field test (the Sun), unlike the pulsar bound.
* **Model dependence.**  A parameter of the post-Newtonian framework, not an observable; the
  preferred frame is assumed to be that of the cosmic microwave background.
* One data point.  The noise range of the capability for alpha2 is uniform in [-1, 1]: a
  theory with an unsuppressed preferred-frame effect of order one misses by six to
  seven decades.
