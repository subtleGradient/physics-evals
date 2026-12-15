"""Newtonian gravity, visible matter only: galaxies and galaxy lensing."""
import math

import numpy as np
from pe_theory import observable


def baryonic_speed_squared(inputs):
    """V^2 of the visible matter: gas + stars at the adopted mass-to-light ratios.

    SPARC writes an outward pull as a negative speed, hence v|v|.
    """
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    return gas * np.abs(gas) + inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    squared = baryonic_speed_squared(inputs)
    # Where the visible matter pulls outward there is no circular orbit; report a token 1 km/s.
    # Calibration data, when offered, are not used: there is nothing to fit.
    return {"v_circ_kms": np.sqrt(np.maximum(squared, 1.0))}


@observable("galaxy.radial_acceleration")
def radial_acceleration(inputs, ctx):
    """The centripetal acceleration is the Newtonian acceleration of the visible matter."""
    return {"g_obs_m_s2": np.asarray(inputs["g_bar_m_s2"], dtype=float)}


@observable("galaxy.tully_fisher")
def tully_fisher(inputs, ctx):
    """No flat part exists; the speed at the outermost measured radius is that of the visible matter there."""
    return {"v_flat_kms": max(float(inputs["v_baryon_outer_kms"]), 1.0)}


@observable("lensing.galaxy_acceleration")
def lensing_acceleration(inputs, ctx):
    """Light as Newtonian corpuscles (Soldner 1801): half the relativistic deflection, visible matter only.

    For a point mass the excess surface density is M / (pi R^2), so the quantity
    4 G DeltaSigma that the eval reports is (4 / pi) g_bar for the full
    relativistic deflection and half of that here.
    """
    g_bar = np.asarray(inputs["g_bar_m_s2"], dtype=float)
    return {"g_lens_m_s2": 0.5 * (4.0 / math.pi) * g_bar}


@observable("lensing.mass_ratio")
def lensing_mass_ratio(inputs, ctx):
    """Corpuscular light falls like matter: half the relativistic deflection for the same mass, at any scale."""
    return {"lensing_to_dynamical_mass_ratio": np.full(len(inputs["sigma_star_kms"]), 0.5)}
