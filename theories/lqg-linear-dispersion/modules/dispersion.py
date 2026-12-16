"""The early loop-quantum-gravity claim: the speed of light depends on energy at first order in E/E_Planck.

Gambini and Pullin (1999) propagated Maxwell's equations on a semiclassical "weave" state of quantum
geometry and found a correction to the dispersion relation linear in (Planck length x wavenumber);
Alfaro, Morales-Tecotl and Urrutia (2000-2002) found terms of the same order.  In the
parametrization of Amelino-Camelia et al. (1998), used by the Fermi-LAT analysis this eval is built on,

    v(E) = c (1 - xi E / E_Planck),

a photon of observed energy E from redshift z arrives later than a low-energy photon by

    delay = xi (E / E_Planck) kappa_1 / H0,      kappa_1 = int_0^z (1 + z') dz' / (H(z')/H0),

which is the eval's Eq. (3) with n = 1 (the factor (1+n)/2 is one).  kappa_1 and H0 are inputs.
E_Planck = sqrt(hbar c^5 / G) from the measured constants.  xi is a declared postulate (one).

Caveat stated in the README and the manifest: in Gambini and Pullin's own result the sign of the
linear term depends on the photon's helicity (birefringence), so an unpolarized burst would be
broadened by this amount rather than delayed on average.  The eval asks for a helicity-independent
lag; this module answers the helicity-independent reading with high energies late.  The cell is
marked as implied (stated: false).
"""
import math

from pe_theory import observable


def planck_energy_gev(ctx):
    c = ctx.constants["c"]
    joule = math.sqrt(ctx.constants["hbar"] * c ** 5 / ctx.constants["G"])
    return joule / ctx.constants["eV"] / 1e9


def hubble_time_s(inputs, ctx):
    metres_per_mpc = 1e6 * ctx.constants["pc"]
    return metres_per_mpc / (inputs["hubble_constant_km_s_mpc"] * 1e3)


@observable("lorentz.photon_time_of_flight")
def photon_time_of_flight(inputs, ctx):
    xi = ctx.parameters["xi_linear"]
    linear = xi * inputs["kappa_1"] * hubble_time_s(inputs, ctx) / planck_energy_gev(ctx)
    # No term of order (E/E_Planck)^2 is claimed at this order; a second-order term with a
    # coefficient of order one would be 1e-20 s/GeV^2, nineteen orders below the data.
    answer = {"lag_linear_s_per_gev": linear, "lag_quadratic_s_per_gev2": 0.0}
    return {name: answer[name] for name in ctx.outputs}
