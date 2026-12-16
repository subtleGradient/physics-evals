# starobinsky-inflation

Starobinsky's R + R^2 gravity: the simplest f(R) modification of general relativity, and the
inflation model with the best-known definite prediction.

## What is claimed

The gravitational action has one more term, R^2/(6 M^2). At the curvatures of the very early
universe that term drives a period of accelerated expansion without any added scalar field; seen in
the Einstein frame it is a scalar ("scalaron") rolling down a plateau. The quantum fluctuations of
the scalaron become the primordial density perturbations. Their spectrum is nearly, and not exactly,
scale invariant, and the primordial gravitational waves are weak:

    n_s = 1 - 2/N,      r = 12/N^2      (N e-folds before the end of inflation; leading order in 1/N).

## What is computed here

`modules/inflation.py` computes the slow-roll parameters from the Einstein-frame potential
(3/4) M^2 (1 - exp(-sqrt(2/3) phi))^2 at first order, solves for the field value N e-folds before the
end, and returns n_s and r at the pivot scale the eval names. The potential itself is quoted from
the literature and not re-derived from the action. The mass M drops out.

The one input that is not derived is N. It is declared as a postulate, N = 55 at k = 0.05/Mpc, with a
half-range of 5, and the range is propagated into the stated uncertainty:

    n_s = 0.9650 +- 0.0031 (k = 0.05/Mpc),      r = 0.0031 +- 0.0005 (k = 0.002/Mpc, where N = 58.2).

The measured n_s is 0.9649 +- 0.0042 (Planck 2018, within Lambda-CDM); the limit on r is 0.058.

**The central value agrees with the measurement to 0.0001. That is a coincidence of the round number
N = 55 and should not be read as precision.** (The leading-order formula 1 - 2/N gives 0.9636 at the
same N; the first-order slow-roll calculation done here is 0.0014 higher.) What the model states is
the interval 0.962 to 0.968 for N between 50 and 60, and the measurement lies inside it. The theory
reads no constants and no data, so there is nothing it could have leaked from; the only route by
which the answer could have been steered is the choice of N, discussed below.

## What is honest to claim

- The prediction was published in 1980-81, long before the tilt was measured; in that sense it is a
  genuine prediction and the status quo has none (its n_s is a fitted number).
- **N was not predicted.** The range 50 to 60 is conventional, and everybody who uses it today knows
  the data. With N free the model predicts a relation between n_s and r, not n_s itself.
- The measured n_s is a parameter of a Lambda-CDM fit to the CMB (see the eval's caveats), and its
  value moves by a standard deviation or so when the model is extended. Recent analyses that combine
  ACT and DESI data report a higher n_s (about 0.974), in mild tension with this model; that
  number is not in this repository.
- r = 0.003 is far below the present limit. The eval cannot distinguish it from zero. The planned
  CMB polarization experiments are designed to reach it; that is the test that matters.
- Many other plateau models (Higgs inflation, alpha-attractors) give the same numbers.

## The same calculation with N computed (third session)

`fluid4d` contains this model as one of its postulates and, in the third session, stopped typing N: its module
(`theories/fluid4d/modules`, declared `same_physics_as: starobinsky-inflation`) computes the number of e-folds
from the measured amplitude of the fluctuations, between instantaneous reheating and a reheating as late as
the freeze-out of the neutron-to-proton ratio: N = 48.9 +- 7.1, n_s = 0.9595 +- 0.0060, r = 0.0041. That is
0.8 sigma from the measurement, also a pass. This row keeps the literature's statement, N between 50 and 60
("the conventional range", from memory, unchecked: no paper on this machine prints it), for two reasons the
reviewer gave: the wide bracket belongs to a theory that names no matter fields, and with ordinary matter the
scalaron's decay is calculable and the published number is near the middle of the range (again from memory).
The centre N = 55 was typed here by someone who knew the measurement. The verdict does not hang on it: over
the whole stated range the tilt runs from 0.960 to 0.967, within 1.2 sigma of 0.9649 +- 0.0042 at both ends.

## Out of scope

Everything else. At the curvatures of the solar system, of binary pulsars and of the late universe
the R^2 term is suppressed by (curvature / M^2), more than 60 orders of magnitude, and the theory
is general relativity; those cells are not borrowed here, to keep the row to what the model adds.
It does not explain dark energy or dark matter.

## References

Cited from memory; none is on this machine.

- A. A. Starobinsky, Phys. Lett. B 91, 99 (1980).
- V. F. Mukhanov and G. V. Chibisov, JETP Lett. 33, 532 (1981).
- Planck Collaboration 2020, A&A 641, A10 (arXiv:1807.06211).

## Changelog

- 0.2 (2026-12-15): `invokes` and `stances` added.
