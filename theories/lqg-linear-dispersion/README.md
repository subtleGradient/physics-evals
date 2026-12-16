# lqg-linear-dispersion

A historical variant of [loop-quantum-gravity](../loop-quantum-gravity/): the early claim that the
granularity of quantum space makes the speed of light depend on energy at first order in
E/E_Planck. It differs from that row in one cell.

## What is claimed

Gambini and Pullin (1999) studied Maxwell's equations on a semiclassical "weave" state of loop quantum
gravity and found a correction to the photon dispersion relation linear in (Planck length x
wavenumber). Alfaro, Morales-Tecotl and Urrutia (2000, 2002) found corrections of the same order for
neutrinos and photons. Together with the proposal of Amelino-Camelia et al. (1998) to look for such an
effect in the arrival times of gamma-ray-burst photons, this was for a decade the most quoted
observable consequence of the theory.

## What is computed here

`modules/dispersion.py` answers `lorentz/vacuum-dispersion-grb` with

    v(E) = c (1 - xi E / E_Planck),     delay per unit energy = xi kappa_1 / (H0 E_Planck),

where kappa_1 and H0 are the eval's inputs, E_Planck = sqrt(hbar c^5 / G) is computed from the
measured constants hbar, c, G, and xi = 1 is a declared postulate. The quadratic coefficient is
answered as zero. Everything else is the assumed classical limit, general relativity (and, for the
cosmology pack, flat Lambda-CDM with the status quo's fitted inputs), borrowed from `status-quo` exactly
as in `loop-quantum-gravity`.

## Caveats, stated plainly

- **xi = 1 is a benchmark, not a derived number.** The weave calculations give a coefficient of order
  one that depends on the state. The cell is marked `implied` (`stated: false`) for this reason. The
  implementer knew the Fermi-LAT limits when writing it.
- **Helicity.** In Gambini and Pullin's result the sign of the linear term depends on the photon's
  helicity (birefringence). An unpolarized burst would then be broadened rather than delayed on
  average, and the much stronger bounds from the polarization of distant sources would apply. The eval
  asks for a helicity-independent lag, and this row answers that reading, with high energies late.
- **The programme no longer claims this.** The weave states are not solutions of the full theory's
  constraints, and the discrete area spectrum is argued to be compatible with Lorentz invariance. The
  row is `historical` for that reason; the present-day row is `loop-quantum-gravity`.

## Result, and how to read it

Two statements have to be read together: "Fermi-LAT excluded a linear term at the Planck scale", and
this row's TENSION (chi2/dof = 2.1) on `lorentz/vacuum-dispersion-grb`. Both are right, about
different numbers. `derivations/bound_on_xi.py` works it out on the eval's own error model
(output in `derivations/bound_on_xi.out`; xi is not fitted, the script only reports):

| | |
|---|---|
| what the eval's data prefer | xi = 0.12 +- 0.26 (GRB 090510 carries it; the other three bursts are ten times less precise) |
| one-sided 95% bound | xi < 0.55, that is E_QG > 1.8 E_Planck: the paper's limit for GRB 090510 with allowance for intrinsic source lags (its Table V), which is what the eval is built from |
| xi = 1 (this row) | 3.4 standard deviations from the preferred value (Delta chi2 = 11.4 for the one number) |
| xi = 0 (Lorentz invariance) | 0.5 standard deviations from it |
| the board's statistic | chi2 over eight numbers (a linear and a quadratic coefficient for each of four bursts): 16.8 for xi = 1, 5.6 for xi = 0; per degree of freedom 2.10 and 0.70. The eval's rule is PASS up to 2, TENSION up to 4 |

So: **by this eval's data, xi = 1 is disfavoured at 3.4 standard deviations as a one-parameter
hypothesis, and excluded at 95% (the bound is E_QG > 1.8 E_Planck); it is not excluded at five.** The
board says TENSION rather than FAIL because its verdict is a chi-squared per degree of freedom over
eight numbers, seven of which hardly depend on xi; that dilution is a property of the eval's rule and
is the same for every theory. The stronger statement in the literature rests on the same paper's
limits without the allowance for source effects (E_QG above 7.6 E_Planck for GRB 090510, recalled
from memory) and on later bursts; the eval deliberately uses the conservative limits, and the later
data are not in the repository (see the wish list).

## Cosmology

As in `loop-quantum-gravity`: the cosmology pack is answered by flat Lambda-CDM with the same fitted
inputs the status quo uses, borrowed from `status-quo`. Nothing in those cells is a prediction of
this row.

## References

Cited from memory unless noted.

- R. Gambini and J. Pullin, Phys. Rev. D 59, 124021 (1999), arXiv:gr-qc/9809038.
- J. Alfaro, H. A. Morales-Tecotl and L. F. Urrutia, Phys. Rev. Lett. 84, 2318 (2000); Phys. Rev. D 65, 103509 (2002).
- G. Amelino-Camelia, J. Ellis, N. E. Mavromatos, D. V. Nanopoulos and S. Sarkar, Nature 393, 763 (1998).
- V. Vasileiou et al., Phys. Rev. D 87, 122001 (2013), arXiv:1305.3463 (the eval's source; its Eq. 3 is the formula above).

## Changelog

- 0.3 (2026-12-15): `invokes` and `stances` added; the foundations evals of the quantum pack borrowed from `status-quo` (`modules/quantum_foundations.py`) and flagged, as in theories/loop-quantum-gravity.
