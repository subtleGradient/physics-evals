"""P6: the condensed medium adds to the pull of visible matter by a Bose factor in sqrt(g_N / a0)."""
import numpy as np
from pe_theory import borrow, observable

import medium

# Only the theory-neutral thin-lens projection is taken from mond's module; no observable is.
projection = borrow("mond", "modules/galaxies.py", only=[])


def response(y):
    """nu(y) = 1 / (1 - exp(-sqrt(y))):  1 for y >> 1 (Newton), y^-1/2 for y << 1 (scale-free)."""
    return 1.0 / -np.expm1(-np.sqrt(np.maximum(y, np.finfo(float).tiny)))


def boosted(g_newton, ctx):
    g_newton = np.asarray(g_newton, dtype=float)
    return g_newton * response(np.abs(g_newton) / medium.critical_acceleration(ctx))


@observable("galaxy.radial_acceleration")
def radial_acceleration(inputs, ctx):
    return {"g_obs_m_s2": boosted(inputs["g_bar_m_s2"], ctx)}


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    kilometre = 1e3
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) * kilometre for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    # Newtonian v^2 of the visible matter; SPARC writes an outward pull as a negative speed.
    squared = gas * np.abs(gas) + inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)
    radius = np.asarray(inputs["radius_kpc"], dtype=float) * kilometre * ctx.constants["pc"]
    speed_squared = boosted(squared / radius, ctx) * radius
    # Where the visible matter pulls outward there is no circular orbit; report a token 1 km/s.
    return {"v_circ_kms": np.sqrt(np.maximum(speed_squared, kilometre ** 2)) / kilometre}


@observable("galaxy.tully_fisher")
def tully_fisher(inputs, ctx):
    # The same law at the outermost measured radius, from the Newtonian pull of the visible matter there.
    kilometre = 1e3
    radius = inputs["radius_outer_kpc"] * kilometre * ctx.constants["pc"]
    squared = (inputs["v_baryon_outer_kms"] * kilometre) ** 2
    return {"v_flat_kms": float(np.sqrt(boosted(squared / radius, ctx) * radius)) / kilometre}


@observable("lensing.galaxy_acceleration")
def lensing_acceleration(inputs, ctx):
    # P4: light and matter see one metric, so the lens is the apparent mass nu * M of a point mass,
    # projected along the line of sight.  In units of sqrt(G M / a0) that mass is nu(1 / x^2) M.
    g_bar = np.asarray(inputs["g_bar_m_s2"], dtype=float)
    x = 1.0 / np.sqrt(g_bar / medium.critical_acceleration(ctx))
    return {"g_lens_m_s2": g_bar * projection.lensing_ratio(x, lambda r: response(1.0 / r ** 2))}
