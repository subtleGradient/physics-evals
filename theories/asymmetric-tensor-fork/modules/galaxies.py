"""Galactic sector of the fork: the manuscripts' acceleration scale and asymptotes, with a smooth yield law.

Permalink base (P): https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex

Kept:     a0(z) = c^2 / (2 pi R_h0 (1 + z)), no number per galaxy, Newtonian motion far above a0,
          v^4 = a0 G M far below it (P#L1670-L1716); lensing of a dispersion-supported galaxy by the
          isotropic index alone (P#L1736-L1760).
Changed:  the abrupt switch at r_t = sqrt(G M_bar / a0), with the total mass, becomes the local law
          g = nu(g_N / a0) g_N of modules/medium.py (departure F1).
Changed:  light.  The manuscripts give light a second, 'cylindrical' index that ends in a ring at
          R_max = v_rot / H0 (P#L1736-L1755).  The fork drops that index: light is refracted by the one
          scalar admittance that also sets the rate of clocks and the motion of bodies (postulate K2), so
          the lensing mass is the dynamical mass.  The projection of a spherical apparent mass is the
          function lensing_ratio of theories/mond, borrowed and declared.
Calibration data are ignored, as in the original: nothing is fitted per galaxy.
"""
import math

import numpy as np
from pe_theory import borrow, observable

import medium

mond = borrow("mond", "modules/galaxies.py", only=[])          # registers nothing; lensing_ratio is called below


def newtonian_speed_squared(inputs):
    """V^2 of the visible matter, (km/s)^2."""
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    return gas * np.abs(gas) + inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    """v^2 / r = nu(g_N / a0) g_N at every radius, with g_N = V_bar^2 / r of the visible matter."""
    radius = np.asarray(inputs["radius_kpc"], dtype=float) * 1e3 * ctx.constants["pc"]
    squared = np.maximum(newtonian_speed_squared(inputs), 1.0) * 1e6          # (m/s)^2; a token 1 km/s where the pull is outward
    ratio = medium.nu(squared / radius / medium.yield_acceleration(ctx))
    return {"v_circ_kms": np.sqrt(ratio * squared) / 1e3}


@observable("galaxy.radial_acceleration")
def radial_acceleration(inputs, ctx):
    g_bar = np.asarray(inputs["g_bar_m_s2"], dtype=float)
    return {"g_obs_m_s2": medium.nu(g_bar / medium.yield_acceleration(ctx)) * g_bar}


@observable("galaxy.tully_fisher")
def tully_fisher(inputs, ctx):
    """v_rot^4 = a0(z) G M_bar (P#L1715), the limit of the smooth law far outside an isolated mass, kept as printed."""
    gm = ctx.constants["GM_sun"] * (inputs["stellar_mass_msun"] + inputs["gas_mass_msun"])
    return {"v_flat_kms": math.sqrt(math.sqrt(medium.yield_acceleration(ctx, inputs["redshift"]) * gm)) / 1e3}


@observable("lensing.galaxy_acceleration")
def lensing_acceleration(inputs, ctx):
    """Point-mass lens with the apparent mass nu(g_N / a0) M inside each sphere; a0 at the lens redshift (P#L1677)."""
    g_bar = np.asarray(inputs["g_bar_m_s2"], dtype=float)
    x = 1.0 / np.sqrt(g_bar / medium.yield_acceleration(ctx, inputs["redshift_lens"]))
    return {"g_lens_m_s2": g_bar * mond.lensing_ratio(x, lambda r: medium.nu(1.0 / r ** 2))}


@observable("lensing.mass_ratio")
def lensing_mass_ratio(inputs, ctx):
    """One admittance for light and for bodies: the lensing mass is the dynamical mass."""
    return {"lensing_to_dynamical_mass_ratio": np.ones(len(inputs["sigma_star_kms"]))}
