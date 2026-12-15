"""Flat Lambda-CDM background: distances, expansion rate, and the sound horizon.

Postulates used: general relativity on a homogeneous, isotropic, spatially flat
universe filled with pressureless matter, black-body photons at the measured CMB
temperature, massless neutrinos and a cosmological constant, so that

    E(z)^2 = [H(z)/H0]^2 = Omega_m (1 + z)^3 + Omega_r (1 + z)^4 + 1 - Omega_m - Omega_r,

with Omega_r h^2 = omega_gamma [1 + N_eff (7/8) (4/11)^(4/3)] computed from T_cmb.
Before last scattering, sound travels in the photon-baryon plasma at
c / sqrt(3 (1 + R)), R = 3 rho_b / (4 rho_gamma).

Numbers fitted to data and declared: Omega_m and H0 (observables.d/_shared.yaml).
H0 is fitted to the angular size of the sound horizon in the CMB, as in the
standard analysis; it is not a prediction.  N_eff is the Standard-Model value.
The baryon density and the redshifts of last scattering and of the drag epoch
are inputs of the evals that need them.  The supernova absolute magnitude is not
computed; the evals that need it profile a constant for every theory alike.

Truncation, stated as sigma where it matters: the neutrinos are massless (the
real ones have at least 0.06 eV; at Planck's parameters the massless calculation
gives a sound horizon 0.11% and an acoustic angle 0.07% below Planck's own), and the recombination history is not
computed (z_* and z_drag are taken as given).  Together with the error of the
baryon density given as input (0.7%, worth 0.07% in the sound horizon) the
early-universe answers are good to about one part in a thousand.
"""
import numpy as np
from pe_cosmology import (Background, answer_bao_absolute, answer_cmb_acoustic_scale, blackbody_density_parameter,
                          neutrino_to_photon_density, register)
from pe_theory import observable

EARLY_ACCURACY = 1e-3          # fractional; see "Truncation" above


def photon_density(ctx):
    """omega_gamma = Omega_gamma h^2 of a black body at the measured CMB temperature."""
    return blackbody_density_parameter(ctx.constants["T_cmb"], ctx.constants)


def background(ctx):
    omega_m, h0 = ctx.parameters["Omega_m"], ctx.parameters["H0_km_s_mpc"]
    radiation = photon_density(ctx) * (1 + neutrino_to_photon_density(ctx.parameters["N_eff"]))
    omega_r = radiation / (h0 / 100) ** 2
    return Background(lambda z: np.sqrt(omega_m * (1 + z) ** 3 + omega_r * (1 + z) ** 4 + 1 - omega_m - omega_r),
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
    """Black-body radiation in an expanding universe with photon number conserved cools adiabatically:
    every wavelength stretches with the scale factor, so T(z) = T0 (1 + z).  No parameter."""
    return {"T_K": ctx.constants["T_cmb"] * (1 + np.asarray(inputs["z"], dtype=float))}


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    """Base Lambda-CDM initial conditions: a power law with a fitted tilt, and no tensor modes.

    n_s is one of the model's six fitted numbers; nothing in the model predicts it.  r = 0 is an
    assumption of the base model.  The same answer at every pivot scale (no running).
    """
    answer = {"n_s": ctx.parameters["n_s"], "r": 0}
    return {name: answer[name] for name in ctx.outputs}
