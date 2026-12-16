"""P5 + P6: the dark component gathered around visible matter adds its gravity, nu(g_N / a0) g_N in all."""
import numpy as np
from pe_lensing import lensing_ratio
from pe_theory import observable

import medium


response, boosted = medium.response, medium.boosted


@observable("galaxy.radial_acceleration")
def radial_acceleration(inputs, ctx):
    return {"g_obs_m_s2": boosted(inputs["g_bar_m_s2"], ctx)}


def speed_kms(inputs, ctx):
    """Circular speed at the radii of 'inputs' from the visible matter as given."""
    kilometre = 1e3
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) * kilometre for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    # Newtonian v^2 of the visible matter; SPARC writes an outward pull as a negative speed.
    stars = inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)
    squared = gas * np.abs(gas) + stars
    radius = np.asarray(inputs["radius_kpc"], dtype=float) * kilometre * ctx.constants["pc"]
    speed_squared = boosted(squared / radius, ctx) * radius
    # Where the visible matter pulls outward there is no circular orbit; report a token 1 km/s.
    return np.sqrt(np.maximum(speed_squared, kilometre ** 2)) / kilometre


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    # No number per galaxy: when part of a curve is offered it is not used.  (Up to 0.4 one stellar mass
    # scale per galaxy was fitted to the offered part.)
    return {"v_circ_kms": speed_kms(inputs, ctx)}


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
    return {"g_lens_m_s2": g_bar * lensing_ratio(x, lambda r: response(1.0 / r ** 2))}


@observable("lensing.mass_ratio")
def lensing_mass_ratio(inputs, ctx):
    # P4: light and matter move on one metric whose two potentials are equal, so the mass that bends
    # light is the mass that holds the stars, whatever produces it (visible matter or the medium's response).
    return {"lensing_to_dynamical_mass_ratio": np.ones(len(inputs["sigma_star_kms"]))}
