"""Flat w0-wa-CDM background: Lambda-CDM with a dark energy whose equation of state changes with time.

Postulates: general relativity on a homogeneous, isotropic, spatially flat universe filled with
pressureless matter, black-body photons at the measured CMB temperature, massless neutrinos, and a
dark energy with the Chevallier-Polarski-Linder equation of state

    w(a) = w0 + wa (1 - a),          a = 1 / (1 + z).

Energy conservation, d ln rho / d ln a = -3 (1 + w), integrates in closed form:

    rho_de(z) / rho_de(0) = (1 + z)^(3 (1 + w0 + wa)) exp(-3 wa z / (1 + z)),

so that

    E(z)^2 = Omega_m (1+z)^3 + Omega_r (1+z)^4 + (1 - Omega_m - Omega_r) rho_de(z)/rho_de(0).

w0 = -1, wa = 0 is exactly the background of theories/status-quo (flat Lambda-CDM); this module is
that module with the one extra factor, and uses the same routines of sdk/python/pe_cosmology.py.
It is a parametrization, not a model of what the dark energy is: w0 and wa are fitted, together
with Omega_m and H0 (derivations/fit_cosmology.py).  For w0 + wa < 0 the dark energy is
negligible before recombination and the sound horizon is the standard one, with the truncation
theories/status-quo states (massless neutrinos, recombination history taken as given: one part in
a thousand).

Only the background is implemented; no eval here asks for the perturbations of the dark energy.
"""
import numpy as np
from pe_cosmology import (Background, answer_bao_absolute, answer_cmb_acoustic_scale, blackbody_density_parameter,
                          neutrino_to_photon_density, register)
from pe_theory import Abstain, observable

EARLY_ACCURACY = 1e-3          # fractional; see the docstring


def photon_density(ctx):
    """omega_gamma = Omega_gamma h^2 of a black body at the measured CMB temperature."""
    return blackbody_density_parameter(ctx.constants["T_cmb"], ctx.constants)


def dark_energy_density(z, w0, wa):
    """rho_de(z) / rho_de(0) for w(a) = w0 + wa (1 - a)."""
    return (1 + z) ** (3 * (1 + w0 + wa)) * np.exp(-3 * wa * z / (1 + z))


def background(ctx):
    omega_m, h0, w0, wa = (ctx.parameters[name] for name in ("Omega_m", "H0_km_s_mpc", "w0", "wa"))
    radiation = photon_density(ctx) * (1 + neutrino_to_photon_density(ctx.parameters["N_eff"]))
    omega_r = radiation / (h0 / 100) ** 2
    omega_de = 1 - omega_m - omega_r
    return Background(lambda z: np.sqrt(omega_m * (1 + z) ** 3 + omega_r * (1 + z) ** 4 + omega_de * dark_energy_density(z, w0, wa)),
                      omega_k=0.0, h0_km_s_mpc=h0, c_km_s=ctx.constants["c"] / 1000)


def baryon_photon_ratio(inputs, ctx):
    """R0 = 3 rho_b / (4 rho_gamma) today, from the baryon density the eval supplies."""
    return 3 * inputs["omega_b_h2"] / (4 * photon_density(ctx))


register(background)


@observable("cosmo.cmb_acoustic_scale")
def cmb_acoustic_scale(inputs, ctx):
    outputs = answer_cmb_acoustic_scale(background(ctx), inputs, baryon_photon_ratio(inputs, ctx))
    return outputs, {"sigma": {"theta_star_100": EARLY_ACCURACY * outputs["theta_star_100"]}}


@observable("cosmo.bao_absolute")
def bao_absolute(inputs, ctx):
    outputs = answer_bao_absolute(background(ctx), inputs, baryon_photon_ratio(inputs, ctx))
    return outputs, {"sigma": {"distance_over_rd": EARLY_ACCURACY * outputs["distance_over_rd"]}}


@observable("cosmo.cmb_temperature")
def cmb_temperature(inputs, ctx):
    """The dark energy does not exchange energy with the photons, so the black body cools adiabatically:
    T(z) = T0 (1 + z), as in any Robertson-Walker expansion with photon number conserved.  No parameter."""
    return {"T_K": ctx.constants["T_cmb"] * (1 + np.asarray(inputs["z"], dtype=float))}


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    raise Abstain("a parametrization of the late-time dark energy; it says nothing about initial conditions")
