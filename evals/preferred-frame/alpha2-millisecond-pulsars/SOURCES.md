# alpha2-millisecond-pulsars: sources

Files (text extracted with `pdftotext -layout`; nothing typed from memory):

* ~/Uploads/35_reference-pdfs-3/1403.7377_Will-confrontation-GR-experiment.pdf
* ~/Uploads/38_reference-pdfs-4-invalidation-suite/1802.04303_Oost-Mukohyama-Wang-Einstein-aether-GW170817.pdf

| number | where |
|---|---|
| L = 2 x 10^-9 | Will 2014, Table 4, p. 44: row `α2   spin precession   2 × 10−9   millisecond pulsars` |
| method | Will 2014, Sec. 4.3.2, p. 48: "Today the best bounds on α2 and ξ come from bounding torques on the solitary millisecond pulsars B1937+21 and J1744–1134 [331, 330, 332]" |
| CL = 95 per cent | Oost, Mukohyama & Wang 2018, Eq. (3.8), p. 3: "using data from the isolated millisecond pulsars PSR B1937+21 and PSR J1744−1134, the following constraints were obtained [27], \|α̂1\| ≤ 10−5, \|α̂2\| ≤ 10−9, at 95% confidence" |

## What is compared

The capability `gravity.ppn` (spec/capabilities.d/solar.yaml) has no inputs and returns the
theory's post-Newtonian parameters in Will's notation.  This eval scores `alpha2` alone:

    chi2 = (alpha2 / sigma)^2,   sigma = L / z = 2.0e-9 / 1.960 = 1.0e-9

with L the published limit and z the two-sided Gaussian quantile of the confidence level
(95 per cent, stated by Oost et al. for this measurement).
It is a **null test**: the published result is "no effect seen", the data point is zero,
and a theory passes (p >= 0.001, |alpha2| < 3.29 sigma = 3.4e-9)
when its alpha2 is not much larger than the limit.

## Model dependence and judgment calls

* **Two sources, two roundings** (2 x 10^-9 and 10^-9) of one result (Shao, Caballero, Kramer,
  Wex, Champion & Jessner, Class. Quantum Grav. 30, 165019 (2013), Oost et al.'s reference [27];
  not in ~/Uploads).  The eval uses Will's number with the
  confidence level Oost et al. state: two-sided 95 per cent, sigma = L/1.96.
* **Strong-field caveat**, exactly as in `alpha1-binary-pulsar`: the pulsars measure a
  strong-field analogue alpha2_hat; Will (p. 48) treats it as a bound on alpha2 and so does the
  eval.  For the Einstein-aether theory alpha2_hat differs from alpha2 by terms proportional to
  the unknown neutron-star sensitivity (Oost et al. Eq. 3.9).
* **Model dependence.**  A parameter of the post-Newtonian framework, not an observable.  The
  sources in ~/Uploads say only that the bound comes "from bounding torques on the solitary
  millisecond pulsars"; turning an absence of spin precession into alpha2 needs each pulsar's
  velocity through the preferred frame (taken as the frame of the cosmic microwave background)
  and something about the orientation of its spin axis.  How the original paper did this was
  not checked (paper not available).
* Independent of `alpha2-solar-spin-alignment`.
* One data point.  The noise range of the capability for alpha2 is uniform in [-1, 1]: a
  theory with an unsuppressed preferred-frame effect of order one misses by eight to
  nine decades.
