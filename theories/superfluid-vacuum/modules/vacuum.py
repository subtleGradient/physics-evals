"""Two statements of Volovik's superfluid-vacuum programme that have a number in them.

1. Vacuum energy (arXiv:gr-qc/0005091, Sec. II G, pp.10-11; Sec. III F, p.16).  The zero-point sum
   of the effective theory is not the vacuum energy: for a liquid that holds itself together the
   pressure is zero in equilibrium and so is the gravitating vacuum energy (Eq. 23).  Matter
   disturbs the equilibrium; then "the vacuum energy ... must be of order of the energy density of
   matter" (p.11).  Read literally,

       rho_vacuum = ratio x rho_matter ,   ratio = 1 ,

   and in a flat universe rho_vacuum + rho_matter = 3 H0^2 / (8 pi G), so
   rho_vacuum = ratio / (1 + ratio) of the critical density.  Flatness is our addition.  The review
   gives no spread; half a decade is returned as a declared reading of "of order".

2. Dispersion (Eq. 260 and p.79; p.89).  E^2 = c^2 p^2 + gamma p^4 with gamma > 0: group velocity
   c (1 + (3/2) gamma p^2 / c^2).  With gamma = coefficient x c^2 / p_Planck^2 a photon of energy E
   from redshift z arrives EARLIER than a soft one by

       (3/2) coefficient (E / E_Planck)^2 kappa_2 / H0        (the eval's Eq. 3 with n = 2),

   and there is no term linear in E.  E_Planck = sqrt(hbar c^5 / G).
"""
import math

from pe_theory import observable


def hubble_per_s(inputs, ctx):
    return inputs["hubble_constant_km_s_mpc"] * 1e3 / (1e6 * ctx.constants["pc"])


@observable("cosmo.dark_energy_density")
def dark_energy_density(inputs, ctx):
    c, gravitation, hbar = ctx.constants["c"], ctx.constants["G"], ctx.constants["hbar"]
    ratio = ctx.parameters["vacuum_to_matter_ratio"]
    critical = 3 * hubble_per_s(inputs, ctx) ** 2 / (8 * math.pi * gravitation)
    planck_density = c ** 5 / (hbar * gravitation ** 2)
    answer = ratio / (1 + ratio) * critical / planck_density
    # "of order": half a decade either way (a declared reading); the harness wants a linear sigma at the answer
    spread = ctx.parameters["of_order_spread_dex"] * math.log(10) * answer
    return {"vacuum_density_planck_units": answer}, {"sigma": {"vacuum_density_planck_units": spread}}


@observable("lorentz.photon_time_of_flight")
def photon_time_of_flight(inputs, ctx):
    c = ctx.constants["c"]
    planck_energy_gev = math.sqrt(ctx.constants["hbar"] * c ** 5 / ctx.constants["G"]) / ctx.constants["eV"] / 1e9
    quadratic = -(3 / 2) * ctx.parameters["quartic_dispersion_coefficient"] * inputs["kappa_2"] / hubble_per_s(inputs, ctx) / planck_energy_gev ** 2
    answer = {"lag_linear_s_per_gev": 0.0, "lag_quadratic_s_per_gev2": quadratic}
    return {name: answer[name] for name in ctx.outputs}
