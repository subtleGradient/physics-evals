# einstein-aether

General relativity plus a unit timelike vector field u (the "aether"): a field of 4-velocities,
that is, a medium that has a rest frame at every point and no other property.  The action is
the most general one with two derivatives of u and has four dimensionless couplings c1..c4
(Jacobson, arXiv:0801.1547; Oost, Mukohyama & Wang, arXiv:1802.04303).  Matter couples to the
metric only.  It is in this repository as the best-studied example of a gravitating medium
with a preferred frame: whatever a new continuum model does, this is what it is up against.

## What is answered

Only what the papers give in closed form (details and citations in `cap_gravity.py`):

| capability | answer | source |
|---|---|---|
| `gravity.ppn` | gamma = beta = 1, xi = alpha3 = 0; alpha1, alpha2 exact functions of the c_i | Jacobson Eqs. (2.2), (2.3); Will 2014 Eqs. (43)-(47) |
| `gw.propagation.lag` | sqrt(1 - c13) - 1 at every frequency | Jacobson Eq. (4.1); Jacobson & Mattingly Table I |
| `relativity.*`, `gravity.free_fall.composition` | special relativity; universal free fall | matter couples to the metric only (Jacobson Sec. 1.1) |
| `gw.polarizations` | declined | radiated shares depend on uncomputed "sensitivities" (Jacobson Sec. 6) |
| `binary.post_keplerian`, `gravity.static_metric` | absent | same reason; no closed form at the order needed |

Light deflection, time delay, perihelia, redshift, gyroscopes and the Nordtvedt effect follow
from `gravity.ppn` through the harness's adapters.

## Parameters

Declared as c13 = c1 + c3, c14 = c1 + c4, c1, c2: a change of variables, made because the data
reach 1e-15 in c13.  Priors are logarithmic (general relativity is the limit where all four
vanish) and cover only the signs the papers call physical: c13 >= 0 (no gravitational
Cherenkov radiation), c14 > 0, c1 > 0, c123 > 0 (positive energy).  Negative values are not
explored.

No eval is a training set for them, so the harness fits all four on the test evals that
respond (flagged "fitted on test" in the results).  That is the point of this baseline: the
verdicts below are not predictions, they say that a corner of parameter space survives.

## What the harness finds

Run of 2026-12-15, evals solar/, strong/ and preferred-frame/:

    fitted c13 = 2.4e-18, c14 = 3.4e-14, c1 = 0.0149, c2 = 2.4e-06
    on alpha1-binary-pulsar, alpha1-lunar-laser-ranging, alpha2-millisecond-pulsars,
       alpha2-solar-spin-alignment, gpb-frame-dragging, gw170817-speed, nordtvedt-llr   (chi2 1.08)
    parameter_sigma: {}      (empty)

20 evals passed, 4 without prediction (double-pulsar, hulse-taylor-pulsar, eht-shadows,
gwtc5-polarization); the residual chi2 of 1.08 is the same as general relativity's on
nordtvedt-llr and gpb-frame-dragging.  The fitted numbers themselves mean little: chi-squared
is flat around them, which is why `parameter_sigma` is empty (the harness reports an
uncertainty only when the minimum is a bowl).  The data give **upper limits**.
`evals/preferred-frame/_tools/aether_limits.py` reads them off with the same harness code
(chi2 rising by 3.84, one coupling at a time, the others at their fitted values):

| combination | this suite | limited by | published |
|---|---|---|---|
| c13 | < 1.4e-15 | gw170817-speed | \|c13\| < 1e-15 (Oost Eq. 1.4) |
| c14, generic c2 | < 4.0e-9 | alpha2-millisecond-pulsars (alpha2 = -c14/2 there) | 0 < c14 <= 2e-7 (Oost Eq. 3.23 i, from the weaker solar bound \|alpha2\| <= 1e-7; the same relation) |
| c14, tuned branch c2 = c14 | < 1.5e-5 | alpha1-binary-pulsar (alpha1 = -4 c14) | 0 < c14 <= 2.5e-5 (Oost Eqs. 3.13, 3.23 ii, from \|alpha1\| <= 1e-4) |
| c2/c14 - 1 on that branch, at c14 = 1e-6 | < 4e-3 | alpha2-millisecond-pulsars | 0 <~ c2 - c14 <~ 2e-7 for c14 > 2e-6 (Oost Eq. 3.23 ii, solar bound) |
| c1 | no limit in [1e-10, 1] | | c14 <~ c1 (Oost Eq. 3.13, from the spin-1 wave speed) |
| c2 | no limit in [1e-10, 1] | | c14 <~ c2 <~ 0.095 (Oost Eq. 3.20, from the spin-0 wave speed and primordial helium) |

So the suite reproduces the published picture: two combinations are pinned to zero at the
1e-15 and 1e-9 level (or 1e-5 on a fine-tuned line), and two couplings, c1 and c2, are left
free by everything asked here.  The published limits on c1 and c2 need the speeds of the
spin-1 and spin-0 waves and the cosmological expansion rate, which no capability asks for yet.

Caveats.  (1) The pulsar bounds are on strong-field analogues of alpha1 and alpha2, which in
this theory differ from the weak-field ones by terms proportional to the neutron star's
sensitivity (Oost Eq. 3.9); Oost et al. decline to use them for that reason, so the 4.0e-9
above is optimistic and their 2e-7 (weak-field, solar) is the safe number.  (2) Fitted on the
evals it is scored on.  (3) Positive couplings only.

## What this means for a medium with a rest frame

* A medium whose only structure is its state of motion, coupled to gravity with strengths of
  order one, predicts alpha1 and alpha2 of order one and a tensor wave speed different from
  light's by order one.  The evals exclude that by 4 to 9 decades (alpha) and 15 decades
  (speed).  Einstein-aether survives only where two of its four couplings are switched off to
  that precision; nothing in the theory explains why they should be.
* What survives is not nothing: a two-parameter family (c1, c2) whose post-Newtonian limit
  and tensor waves are exactly those of general relativity, and which differs in its extra
  wave modes (spin-1 and spin-0, with their own speeds), in compact-body dynamics, and in
  cosmology (Jacobson Secs. 3, 4, 6).  A medium can hide there.
* A new continuum model therefore owes three things before its other successes count:
  its alpha1 and alpha2 (answer `gravity.ppn`, or explain why its rest frame is carried
  along with the solar system and answer the observables directly); a structural reason,
  not a tuned constant, for gravitational waves to travel at the speed of light to 1e-15;
  and its extra wave modes (`gw.polarizations`), which this baseline cannot yet give.
