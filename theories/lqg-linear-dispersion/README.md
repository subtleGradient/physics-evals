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
answered as zero. Everything else is the assumed classical limit, general relativity, borrowed from
`status-quo` exactly as in `loop-quantum-gravity`.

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

## Result

On the eval's error model, which uses the Fermi-LAT limits that allow for intrinsic source lags
(Vasileiou et al. 2013, Table V), xi = 1 comes out at chi2/dof of about 2.1: TENSION, close to the
eval's boundary, driven by GRB 090510. The same paper's limits without that allowance are tighter
(E_QG above several E_Planck) and would fail it; the eval deliberately does not use them.

## References

Cited from memory unless noted.

- R. Gambini and J. Pullin, Phys. Rev. D 59, 124021 (1999), arXiv:gr-qc/9809038.
- J. Alfaro, H. A. Morales-Tecotl and L. F. Urrutia, Phys. Rev. Lett. 84, 2318 (2000); Phys. Rev. D 65, 103509 (2002).
- G. Amelino-Camelia, J. Ellis, N. E. Mavromatos, D. V. Nanopoulos and S. Sarkar, Nature 393, 763 (1998).
- V. Vasileiou et al., Phys. Rev. D 87, 122001 (2013), arXiv:1305.3463 (the eval's source; its Eq. 3 is the formula above).
