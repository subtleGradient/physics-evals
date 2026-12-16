"""General relativity with the matter that is seen: an open universe of baryons and black-body radiation.

Friedmann's equation with no dark matter and no cosmological constant.  The baryon density is the
measured one (Omega_b h^2, declared), the radiation is the black body at the measured CMB temperature
with three massless neutrino families, and the rest of the critical density is spatial curvature:

    E(z)^2 = Omega_b (1 + z)^3 + Omega_r (1 + z)^4 + (1 - Omega_b - Omega_r)(1 + z)^2 .

Omega_b is about 0.05, so the model is close to the empty (Milne) universe at low redshift and far
from flat.  The Hubble constant is the one fitted number (derivations/fit_h0.py).  The initial
fluctuations are not part of the theory; that question is left out of scope.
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
    h2 = (h0 / 100) ** 2
    omega_b = ctx.parameters["omega_b_h2"] / h2
    omega_r = photon_density(ctx) * (1 + neutrino_to_photon_density(FAMILIES)) / h2
    omega_k = 1 - omega_b - omega_r
    return Background(lambda z: np.sqrt(omega_b * (1 + z) ** 3 + omega_r * (1 + z) ** 4 + omega_k * (1 + z) ** 2),
                      omega_k=omega_k, h0_km_s_mpc=h0, c_km_s=ctx.constants["c"] / 1000)


def baryon_photon_ratio(inputs, ctx):
    """R0 = 3 rho_b / (4 rho_gamma) today, from the baryon density the eval supplies for the plasma."""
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
    """In any homogeneous and isotropic metric every wavelength stretches with the scale factor; a black
    body with its photon number conserved stays a black body at T0 (1 + z).  No matter content enters."""
    return {"T_K": ctx.constants["T_cmb"] * (1 + np.asarray(inputs["z"], dtype=float))}
