"""Time of flight of photons in a vacuum whose excitations have E^2 = c^2 p^2 + gamma p^4.

Volovik, gr-qc/0005091, p.79: "the nonlinear correction to the spectrum of chiral particle:
E^2(p) = c^2 p^2 + gamma p^4", with the cut-off playing "the part of the Planck energy scale" (p.51).
There is no term of first order in the energy.  Written in the eval's form,
E^2 = p^2 c^2 [1 - s (E/E_s)^n] with n = 2: s = -1 (superluminal) and E_s = E_Planck / sqrt(gamma in
Planck units), and the arrival delay per GeV^2 is (the eval's Eq. 3)

    tau_2 = s (3/2) kappa_2 / (H0 E_s^2).

E_Planck = sqrt(hbar c^5 / G) from the measured constants; the coefficient is a declared postulate.
"""
import math

from pe_theory import observable


def planck_energy_gev(ctx):
    c = ctx.constants["c"]
    return math.sqrt(ctx.constants["hbar"] * c ** 5 / ctx.constants["G"]) / ctx.constants["eV"] / 1e9


def hubble_time_s(inputs, ctx):
    return 1e6 * ctx.constants["pc"] / (inputs["hubble_constant_km_s_mpc"] * 1e3)


@observable("lorentz.photon_time_of_flight")
def photon_time_of_flight(inputs, ctx):
    gamma = ctx.parameters["quartic_coefficient"]
    quadratic = -gamma * 1.5 * inputs["kappa_2"] * hubble_time_s(inputs, ctx) / planck_energy_gev(ctx) ** 2
    answer = {"lag_linear_s_per_gev": 0.0, "lag_quadratic_s_per_gev2": quadratic}
    return {name: answer[name] for name in ctx.outputs}
