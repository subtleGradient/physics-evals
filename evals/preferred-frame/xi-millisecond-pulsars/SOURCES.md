# xi-millisecond-pulsars: sources

Files (text extracted with `pdftotext -layout`; nothing typed from memory):

* ~/Uploads/35_reference-pdfs-3/1403.7377_Will-confrontation-GR-experiment.pdf

| number | where |
|---|---|
| L = 4 x 10^-9 | Will 2014, Table 4, p. 44: row `ξ   spin precession   4 × 10−9   millisecond pulsars` |
| method | Will 2014, Sec. 4.3.2, p. 48: "Today the best bounds on α2 and ξ come from bounding torques on the solitary millisecond pulsars B1937+21 and J1744–1134 [331, 330, 332]" |

## What is compared

The capability `gravity.ppn` (spec/capabilities.d/solar.yaml) has no inputs and returns the
theory's post-Newtonian parameters in Will's notation.  This eval scores `xi` alone:

    chi2 = (xi / sigma)^2,   sigma = L / z = 4.0e-9 / 1.960 = 2.0e-9

with L the published limit and z the two-sided Gaussian quantile of the confidence level
(not stated by Will; 95 per cent is assumed, see below).
It is a **null test**: the published result is "no effect seen", the data point is zero,
and a theory passes (p >= 0.001, |xi| < 3.29 sigma = 6.7e-9)
when its xi is not much larger than the limit.

## Model dependence and judgment calls

* **Confidence level not stated** by Will; two-sided 95 per cent assumed (sigma = L/1.96).  The
  original paper (Will's reference [332], Shao & Wex, Class. Quantum Grav. 30, 165020 (2013)) is
  not in ~/Uploads.
* **Not a preferred-frame test**: xi measures preferred-LOCATION effects (an anisotropy of local
  gravity induced by the mass distribution of the Galaxy).  It is in this domain because the same
  pulsars and the same technique give the alpha2 bound, and because a medium model generically
  has both effects.  The two bounds use the same two pulsars; how correlated
  they are is not stated in the sources.
* **Strong-field caveat**: neutron stars; a bound on the strong-field analogue of xi, treated as a
  bound on xi (Will p. 48).
* **Model dependence.**  A parameter of the post-Newtonian framework, not an observable; the
  bound needs a model of the Galaxy's mass distribution as seen from the pulsars and something
  about their spin orientations (details in the original paper, not available; not checked).
* The older gravimeter bounds on xi and alpha2 (Earth tides) are mentioned by Will (p. 48)
  without numbers, so no eval is built on them.
* One data point.  The noise range of the capability for xi is uniform in [-1, 1]: a
  theory with an unsuppressed preferred-location effect of order one misses by eight to
  nine decades.
