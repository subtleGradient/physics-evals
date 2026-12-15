"""The generalized Chaplygin gas as the whole dark sector of a flat Friedmann universe.

Postulate: besides baryons and radiation the universe holds one perfect fluid with the equation
of state

    p = -A / rho^alpha ,            A > 0 ,  alpha > -1 .

Energy conservation, d(rho a^3) = -p d(a^3), integrates in closed form:

    rho(a) = rho_0 [ A_s + (1 - A_s) a^(-3 (1 + alpha)) ]^(1 / (1 + alpha)) ,     A_s = A / rho_0^(1 + alpha) .

Early on (a -> 0) the fluid dilutes as a^-3 like pressureless matter with present-day weight
(1 - A_s)^(1/(1 + alpha)); late on it tends to a constant like a cosmological constant.  With general
relativity on a flat homogeneous background,

    E(z)^2 = Omega_r (1+z)^4 + Omega_b (1+z)^3
             + (1 - Omega_b - Omega_r) [ A_s + (1 - A_s) (1+z)^(3 (1 + alpha)) ]^(1 / (1 + alpha)) .

alpha = 0 is exactly flat Lambda-CDM with Omega_m = Omega_b + (1 - Omega_b - Omega_r)(1 - A_s);
alpha = 1 is the original Chaplygin gas.  The two numbers of the fluid are A_s and alpha.

Baryons and radiation are as in the standard model: Omega_b h^2 is a declared measured number
(where an eval supplies it as an input, the input is used), photons are a black body at T_cmb,
neutrinos are massless with N_eff species.  The sound horizon is that of the photon-baryon
plasma (pe_cosmology), with the same truncation as theories/status-quo states: massless
neutrinos and a recombination history that is taken as given (z_* and z_drag are inputs from the
Lambda-CDM analysis of Planck), good to about one part in a thousand.

Only the background is implemented.  The fluid's perturbations (its sound speed is
alpha A_s-dependent and not zero for alpha != 0) are not, and no eval here asks for them.
"""
import numpy as np
from pe_cosmology import (Background, answer_bao_absolute, answer_cmb_acoustic_scale, blackbody_density_parameter,
                          neutrino_to_photon_density, register)
from pe_theory import Abstain, observable

EARLY_ACCURACY = 1e-3          # fractional; see the docstring


def photon_density(ctx):
    """omega_gamma = Omega_gamma h^2 of a black body at the measured CMB temperature."""
    return blackbody_density_parameter(ctx.constants["T_cmb"], ctx.constants)


def fluid_density(z, a_s, alpha):
    """rho(z) / rho_0 of the generalized Chaplygin gas."""
    return (a_s + (1 - a_s) * (1 + z) ** (3 * (1 + alpha))) ** (1 / (1 + alpha))


def background(ctx, omega_b_h2=None):
    h0, a_s, alpha = (ctx.parameters[name] for name in ("H0_km_s_mpc", "A_s", "alpha"))
    little_h_squared = (h0 / 100) ** 2
    omega_b = (ctx.parameters["omega_b_h2"] if omega_b_h2 is None else omega_b_h2) / little_h_squared
    omega_r = photon_density(ctx) * (1 + neutrino_to_photon_density(ctx.parameters["N_eff"])) / little_h_squared
    omega_fluid = 1 - omega_b - omega_r
    return Background(lambda z: np.sqrt(omega_r * (1 + z) ** 4 + omega_b * (1 + z) ** 3 + omega_fluid * fluid_density(z, a_s, alpha)),
                      omega_k=0.0, h0_km_s_mpc=h0, c_km_s=ctx.constants["c"] / 1000)


def baryon_photon_ratio(inputs, ctx):
    """R0 = 3 rho_b / (4 rho_gamma) today, from the baryon density the eval supplies."""
    return 3 * inputs["omega_b_h2"] / (4 * photon_density(ctx))


register(background)


@observable("cosmo.cmb_acoustic_scale")
def cmb_acoustic_scale(inputs, ctx):
    outputs = answer_cmb_acoustic_scale(background(ctx, inputs["omega_b_h2"]), inputs, baryon_photon_ratio(inputs, ctx))
    return outputs, {"sigma": {"theta_star_100": EARLY_ACCURACY * outputs["theta_star_100"]}}


@observable("cosmo.bao_absolute")
def bao_absolute(inputs, ctx):
    outputs = answer_bao_absolute(background(ctx, inputs["omega_b_h2"]), inputs, baryon_photon_ratio(inputs, ctx))
    return outputs, {"sigma": {"distance_over_rd": EARLY_ACCURACY * outputs["distance_over_rd"]}}


@observable("cosmo.cmb_temperature")
def cmb_temperature(inputs, ctx):
    """The dark fluid does not exchange energy with the photons, so the black body cools adiabatically:
    T(z) = T0 (1 + z), as in any Robertson-Walker expansion with photon number conserved.  No parameter."""
    return {"T_K": ctx.constants["T_cmb"] * (1 + np.asarray(inputs["z"], dtype=float))}


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    raise Abstain("the model is a statement about the dark fluid's equation of state; it says nothing about initial conditions")
