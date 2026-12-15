"""Einstein-de Sitter: flat, matter at the critical density, no cosmological constant.

E(z)^2 = (1 - Omega_r)(1 + z)^3 + Omega_r (1 + z)^4, where Omega_r is the black-body
radiation at the measured CMB temperature with three massless neutrino families
(negligible today, needed for the sound horizon).  At low redshift this is
E = (1 + z)^(3/2).  No shape parameter; the Hubble constant is the theory's only
number.  This is the "standard cold dark matter" model of the 1980s, including
its initial conditions.
"""
import numpy as np
from pe_cosmology import (Background, answer_bao_absolute, answer_cmb_acoustic_scale, blackbody_density_parameter,
                          neutrino_to_photon_density, register)
from pe_theory import observable

FAMILIES = 3


def photon_density(ctx):
    return blackbody_density_parameter(ctx.constants["T_cmb"], ctx.constants)


def background(ctx):
    h0 = ctx.parameters["H0_km_s_mpc"]
    omega_r = photon_density(ctx) * (1 + neutrino_to_photon_density(FAMILIES)) / (h0 / 100) ** 2
    return Background(lambda z: np.sqrt((1 - omega_r) * (1 + z) ** 3 + omega_r * (1 + z) ** 4),
                      omega_k=0.0, h0_km_s_mpc=h0, c_km_s=ctx.constants["c"] / 1000)


def baryon_photon_ratio(inputs, ctx):
    return 3 * inputs["omega_b_h2"] / (4 * photon_density(ctx))


register(background)


@observable("cosmo.cmb_acoustic_scale")
def cmb_acoustic_scale(inputs, ctx):
    return answer_cmb_acoustic_scale(background(ctx), inputs, baryon_photon_ratio(inputs, ctx))


@observable("cosmo.bao_absolute")
def bao_absolute(inputs, ctx):
    return answer_bao_absolute(background(ctx), inputs, baryon_photon_ratio(inputs, ctx))


@observable("cosmo.cmb_temperature")
def cmb_temperature(inputs, ctx):
    """Adiabatic cooling of a black body in an expanding universe: T(z) = T0 (1 + z)."""
    return {"T_K": ctx.constants["T_cmb"] * (1 + np.asarray(inputs["z"], dtype=float))}


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    """Scale-invariant initial fluctuations (Harrison 1970; Zel'dovich 1972), the assumption that went
    with this model: equal power per logarithmic interval of scale, n_s = 1 exactly, and no tensor modes."""
    answer = {"n_s": 1, "r": 0}
    return {name: answer[name] for name in ctx.outputs}
