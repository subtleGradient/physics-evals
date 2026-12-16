"""Variant galaxy cells for derivations/07_one_medium_attempt.py.  NOT part of the theory."""
import numpy as np
from pe_lensing import lensing_ratio
from pe_theory import Abstain, observable
from scipy.optimize import minimize_scalar

import medium


@observable("galaxy.radial_acceleration")
def radial_acceleration(inputs, ctx):
    return {"g_obs_m_s2": medium.acceleration(inputs["g_bar_m_s2"], ctx)}


def speed_kms(inputs, ctx, stellar_scale=1.0):
    kilometre = 1e3
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) * kilometre for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    stars = inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)
    squared = gas * np.abs(gas) + stellar_scale * stars
    radius = np.asarray(inputs["radius_kpc"], dtype=float) * kilometre * ctx.constants["pc"]
    speed_squared = medium.acceleration(squared / radius, ctx) * radius
    return np.sqrt(np.maximum(speed_squared, kilometre ** 2)) / kilometre


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    if not ctx.calibration:
        return {"v_circ_kms": speed_kms(inputs, ctx)}
    calibration = ctx.calibration
    target = np.asarray(calibration["targets"]["v_circ_kms"], dtype=float)
    sigma = np.asarray(calibration["sigma"]["v_circ_kms"], dtype=float)
    width = ctx.parameters["upsilon_scatter_dex"]

    def cost(log_scale):
        model = speed_kms(calibration["inputs"], ctx, 10.0 ** log_scale)
        return float(np.sum(((model - target) / sigma) ** 2) + (log_scale / width) ** 2)

    best = minimize_scalar(cost, bounds=(-5.0 * width, 5.0 * width), method="bounded", options={"xatol": 1e-6})
    return {"v_circ_kms": speed_kms(inputs, ctx, 10.0 ** best.x)}, {"fitted": 1}


@observable("galaxy.tully_fisher")
def tully_fisher(inputs, ctx):
    kilometre = 1e3
    radius = inputs["radius_outer_kpc"] * kilometre * ctx.constants["pc"]
    squared = (inputs["v_baryon_outer_kms"] * kilometre) ** 2
    return {"v_flat_kms": float(np.sqrt(medium.acceleration(squared / radius, ctx) * radius)) / kilometre}


@observable("lensing.galaxy_acceleration")
def lensing_acceleration(inputs, ctx):
    g_bar = np.asarray(inputs["g_bar_m_s2"], dtype=float)
    x = 1.0 / np.sqrt(g_bar / medium.critical_acceleration(ctx))
    return {"g_lens_m_s2": g_bar * lensing_ratio(x, lambda r: medium.apparent_ratio(1.0 / r ** 2, ctx, "light"))}


@observable("lensing.mass_ratio")
def lensing_mass_ratio(inputs, ctx):
    if ctx.parameters["light"] == "blind":
        raise Abstain("light does not feel the phonon force, so the ratio depends on g_N / a0 at the Einstein radius, "
                      "which the question (velocity dispersion and redshift only) does not give")
    return {"lensing_to_dynamical_mass_ratio": np.ones(len(inputs["sigma_star_kms"]))}
