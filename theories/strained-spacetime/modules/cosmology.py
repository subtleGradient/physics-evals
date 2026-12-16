"""Space-time as a strained continuum with a cosmic defect (Tartaglia and Radicella 2009): the expansion history.

Postulates (arXiv:0903.4096v2).  Space-time is a four-dimensional continuum whose unstrained state
is flat; its strain is half the difference between the actual metric and the flat one.  The
action is Einstein-Hilbert plus the elastic energy of that strain, with Lame coefficients lambda
and mu (Sec. 3).  A Robertson-Walker universe is the strained state around a point defect; its
only elastic constant is the bulk modulus B = lambda + 2 mu / 3 (Sec. 4), and the scale factor a
is measured from the unstrained reference, a = 1.  With matter minimally coupled (their Eqs. 30, 32):

    H^2 = (3 B / 16) (1 - a^2)^2 / a^4  +  (kappa / 6) [ rho_m0 (a0/a)^3 + rho_r0 (a0/a)^4 ] ,   a = a0 / (1 + z) .

In density parameters, with x = 1 / a0 and flat space (the constraint at z = 0),

    E(z)^2 = Omega_r (1+z)^4 + Omega_m (1+z)^3 + (1 - Omega_m - Omega_r) [ (x^2 (1+z)^2 - 1) / (x^2 - 1) ]^2 .

The elastic term is constant at late times (a cosmological constant), vanishes at 1 + z = a0 and
grows as (1+z)^4 before that: "the behaviour of the elastic potential tracks radiation, curvature
and cosmological constant" (p.15).  The theory has three numbers: a0, B and the matter density
(p.21); here they are a0, Omega_m and H0, with B = 16 (1 - Omega_m - Omega_r) H0^2 / (3 c^2 (1 - x^2)^2).
a0 -> infinity is flat Lambda-CDM.

Matter is one pressureless component.  Baryons enter only through the sound speed of the
photon-baryon plasma (Omega_b h^2 is a declared measured number; where an eval supplies it, the
input is used); photons are a black body at T_cmb, neutrinos massless with N_eff species.  The
early elastic term is in E(z), so it enters the sound horizon like extra radiation.  The sound
horizon has the same truncation as theories/status-quo states (recombination history taken as
given: z_* and z_drag are inputs), good to about one part in a thousand.

Only the background is implemented.  The paper has no perturbation theory.
"""
import numpy as np
from pe_cosmology import (Background, answer_bao_absolute, answer_cmb_acoustic_scale, blackbody_density_parameter,
                          neutrino_to_photon_density, register)
from pe_theory import Abstain, observable

EARLY_ACCURACY = 1e-3          # fractional; see the docstring


def photon_density(ctx):
    """omega_gamma = Omega_gamma h^2 of a black body at the measured CMB temperature."""
    return blackbody_density_parameter(ctx.constants["T_cmb"], ctx.constants)


def elastic_density(z, a0):
    """Elastic energy density over its value today: [(x^2 (1+z)^2 - 1) / (x^2 - 1)]^2 with x = 1/a0."""
    x2 = 1 / a0 ** 2
    return ((x2 * (1 + z) ** 2 - 1) / (x2 - 1)) ** 2


def background(ctx):
    h0, a0, omega_m = (ctx.parameters[name] for name in ("H0_km_s_mpc", "a0_scale_factor_today", "Omega_m"))
    omega_r = photon_density(ctx) * (1 + neutrino_to_photon_density(ctx.parameters["N_eff"])) / (h0 / 100) ** 2
    omega_elastic = 1 - omega_m - omega_r
    return Background(lambda z: np.sqrt(omega_r * (1 + z) ** 4 + omega_m * (1 + z) ** 3 + omega_elastic * elastic_density(z, a0)),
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
    """Matter and light are minimally coupled to the metric (p.15), so photon number is conserved and
    the black body cools as T0 (1 + z) in any Robertson-Walker expansion.  No parameter."""
    return {"T_K": ctx.constants["T_cmb"] * (1 + np.asarray(inputs["z"], dtype=float))}


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    raise Abstain("out of scope: the paper says the defect gives an initial rapid expansion (p.21) but computes no perturbations")


@observable("cosmo.relativistic_species")
def relativistic_species(inputs, ctx):
    """Everything that dilutes like radiation at z_star, other than photons, in standard neutrino species.

    The neutrinos (N_eff of them) and the elastic energy, which at 1 + z >> a0 scales as (1+z)^4:
    Omega_elastic [(x^2 (1+z)^2 - 1)/(x^2 - 1)]^2, against one species' (7/8)(4/11)^(4/3) Omega_gamma (1+z)^4.
    The elastic energy is smooth (the paper has no perturbation theory), not free-streaming particles;
    the eval's number assumes neutrino-like radiation (its theory_laden list), so this comparison tests
    the effect on the early expansion rate.
    """
    h0, a0, omega_m = (ctx.parameters[name] for name in ("H0_km_s_mpc", "a0_scale_factor_today", "Omega_m"))
    omega_gamma = photon_density(ctx) / (h0 / 100) ** 2
    omega_elastic = 1 - omega_m - omega_gamma * (1 + neutrino_to_photon_density(ctx.parameters["N_eff"]))
    z = inputs["z_star"]
    one_species = neutrino_to_photon_density(1) * omega_gamma * (1 + z) ** 4
    return {"n_eff": ctx.parameters["N_eff"] + omega_elastic * elastic_density(z, a0) / one_species}
