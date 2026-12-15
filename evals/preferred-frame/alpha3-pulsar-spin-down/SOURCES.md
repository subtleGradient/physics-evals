# alpha3-pulsar-spin-down: sources

Files (text extracted with `pdftotext -layout`; nothing typed from memory):

* ~/Uploads/35_reference-pdfs-3/1403.7377_Will-confrontation-GR-experiment.pdf

| number | where |
|---|---|
| L = 4 x 10^-20 | Will 2014, Table 4, p. 44: row `α3   pulsar acceleration   4 × 10−20   pulsar Ṗ statistics` |
| method | Will 2014, Sec. 4.3.2, p. 48: "A tight bound on α3 of 4 × 10−20 was obtained from the period derivatives of 21 millisecond pulsars [32, 346]" |

## What is compared

The capability `gravity.ppn` (spec/capabilities.d/solar.yaml) has no inputs and returns the
theory's post-Newtonian parameters in Will's notation.  This eval scores `alpha3` alone:

    chi2 = (alpha3 / sigma)^2,   sigma = L / z = 4.0e-20 / 1.960 = 2.0e-20

with L the published limit and z the two-sided Gaussian quantile of the confidence level
(not stated by Will; 95 per cent is assumed, see below).
It is a **null test**: the published result is "no effect seen", the data point is zero,
and a theory passes (p >= 0.001, |alpha3| < 3.29 sigma = 6.7e-20)
when its alpha3 is not much larger than the limit.

## Model dependence and judgment calls

* **Confidence level not stated** by Will; two-sided 95 per cent assumed (sigma = L/1.96).  The
  original papers (Will's references [32] Bell & Damour, Class. Quantum Grav. 13, 3121 (1996)
  and [346] Stairs et al., Astrophys. J. 632, 1060 (2005)) are not in ~/Uploads.
* **Statistical argument.**  Will describes the effect as "self-accelerations of pulsars"
  (p. 48) and the method as "pulsar Pdot statistics" on "the period derivatives of 21 millisecond
  pulsars": an acceleration along the line of sight adds to the observed period derivative, and
  the bound comes from the distribution over a sample, not from one clean measurement.  (This
  one-line summary of the method is ours; the original papers were not available to check it.)
* **Strong-field caveat**: neutron stars; a bound on the strong-field analogue of alpha3, treated
  as a bound on alpha3 (Will p. 48).
* **Model dependence.**  A parameter of the post-Newtonian framework; preferred frame assumed to
  be that of the cosmic microwave background.  alpha3 is also a momentum-conservation
  parameter: it vanishes in every theory derived from a Lagrangian (Will Table 2, p. 29;
  Jacobson 2008, p. 4: "the five energy-momentum conservation parameters α3, ζ1,2,3,4 vanish simply
  because the theory is derived from a lagrangian"), so this eval separates theories only when one of them is not Lagrangian-based.  The capability's
  own assumption (zeta_1..4 = 0) is a statement about the theory, not about this bound.
* One data point.  The noise range of the capability for alpha3 is uniform in [-1, 1]: a
  theory with an unsuppressed preferred-frame effect of order one misses by nineteen to
  twenty decades.
