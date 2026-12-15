# alpha1-binary-pulsar: sources

Files (text extracted with `pdftotext -layout`; nothing typed from memory):

* ~/Uploads/35_reference-pdfs-3/1403.7377_Will-confrontation-GR-experiment.pdf
* ~/Uploads/38_reference-pdfs-4-invalidation-suite/1802.04303_Oost-Mukohyama-Wang-Einstein-aether-GW170817.pdf

| number | where |
|---|---|
| L = 7 x 10^-5 | Will 2014, Table 4, p. 44: second line of the α1 row, `7 × 10−5   PSR J1738+0333` |
| method | Will 2014, Sec. 4.3.2, p. 48: "The best bound on α1, comes from the orbit of the pulsar–white-dwarf system J1738+0333 [331]"; Sec. 6.1, p. 71 (the system: 8.5-hour orbit, low eccentricity, 1.46 + 0.181 solar masses) |
| not used: 10^-5 at 95 per cent | Oost, Mukohyama & Wang 2018, Eq. (3.8), p. 3: "\|α̂1\| ≤ 10−5, \|α̂2\| ≤ 10−9 at 95% confidence, where (α̂1, α̂2) denotes the strong-field generalization of (α1, α2)", citing Shao & Wex 2012 and Shao et al. 2013 |

## What is compared

The capability `gravity.ppn` (spec/capabilities.d/solar.yaml) has no inputs and returns the
theory's post-Newtonian parameters in Will's notation.  This eval scores `alpha1` alone:

    chi2 = (alpha1 / sigma)^2,   sigma = L / z = 7.0e-5 / 1.960 = 3.6e-5

with L the published limit and z the two-sided Gaussian quantile of the confidence level
(not stated by Will for this number; 95 per cent is assumed, see below).
It is a **null test**: the published result is "no effect seen", the data point is zero,
and a theory passes (p >= 0.001, |alpha1| < 3.29 sigma = 1.2e-4)
when its alpha1 is not much larger than the limit.

## Model dependence and judgment calls

* **Two sources, two numbers.**  Will gives 7 x 10^-5 for this system; Oost et al. give the
  round 10^-5 for the strong-field alpha1 at 95 per cent confidence and attribute it (loosely)
  to the isolated millisecond pulsars.  Both cite Shao & Wex, Class. Quantum Grav. 29, 215018
  (2012), which is not in ~/Uploads, so the original number and its confidence level could not
  be checked.  The eval uses Will's
  specific, weaker number and Oost et al.'s confidence level (two-sided 95 per cent,
  sigma = L/1.96).  With Oost's 10^-5 the eval would be seven times tighter.
* **Strong-field caveat.**  A neutron star is strongly self-gravitating, so the pulsar measures
  a strong-field analogue alpha1_hat that need not equal the weak-field alpha1.  Will, p. 48: "Because these later bounds involve systems with strong internal gravity of
  the neutron stars, they should strictly speaking be regarded as bounds on 'strong field'
  analogues of the PPN parameters.  Here we will treat them as bounds on the standard PPN
  parameters".  The eval does the same.  For the Einstein-aether theory the difference is known
  in form (Oost et al. Eq. 3.9: alpha1_hat = alpha1 + c_-(8 + alpha1) sigma_ae / (2 c1), with
  sigma_ae the neutron star's "sensitivity") but sigma_ae has not been computed for the parameter
  region that survives, so for that theory this eval tests less than it appears to.
* **Model dependence.**  As for every alpha bound: a parameter of the post-Newtonian framework,
  not an observable, and the preferred frame is assumed to be the rest frame of the cosmic
  microwave background.  The pulsar masses come from white-dwarf spectroscopy, not from a
  relativistic fit (Will p. 71).
* Independent of `alpha1-lunar-laser-ranging` (different bodies, different technique).
* One data point.  The noise range of the capability for alpha1 is uniform in [-1, 1]: a
  theory with an unsuppressed preferred-frame effect of order one misses by four to
  five decades.
