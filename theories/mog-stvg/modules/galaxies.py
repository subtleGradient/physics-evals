"""Galaxies in scalar-tensor-vector gravity: the fitted law applied to the visible matter.

Eq. (55) of arXiv:gr-qc/0506021, v^2 = (G0 M(r) / r) G(r)/G0, with G0 M(r)/r read as the Newtonian
V^2 of the visible matter in the plane of the disc (the eval supplies it) and M in sqrt(M0/M) the total
visible mass, as in Eq. (11) of Brownstein & Moffat (arXiv:astro-ph/0702146).
"""
import math

import numpy as np
from pe_theory import Abstain, observable
from scipy.optimize import minimize_scalar

import law

GIGA = 1.0e9


def newtonian_speed_squared(inputs, stellar_scale=1.0):
    """(km/s)^2; SPARC writes an outward pull of the gas as a negative speed."""
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    stars = inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)
    return gas * np.abs(gas) + stellar_scale * stars


def total_mass_msun(inputs, stellar_scale=1.0):
    bulge = inputs["bulge_luminosity_1e9lsun"]
    stars = inputs["upsilon_disk"] * (inputs["luminosity_1e9lsun"] - bulge) + inputs["upsilon_bulge"] * bulge
    return GIGA * (stellar_scale * stars + inputs["helium_factor"] * inputs["hi_mass_1e9msun"])


def speed(inputs, ctx, stellar_scale=1.0):
    x = np.asarray(inputs["radius_kpc"], dtype=float) / ctx.parameters["r0_kpc"]
    squared = np.maximum(newtonian_speed_squared(inputs, stellar_scale), 1.0)          # a token 1 km/s where the pull is outward
    return np.sqrt(squared * law.enhancement(x, total_mass_msun(inputs, stellar_scale), ctx))


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    if not ctx.calibration:
        return {"v_circ_kms": speed(inputs, ctx)}
    calibration = ctx.calibration
    target = np.asarray(calibration["targets"]["v_circ_kms"], dtype=float)
    sigma = np.asarray(calibration["sigma"]["v_circ_kms"], dtype=float)
    width = ctx.parameters["upsilon_scatter_dex"]

    def cost(log_scale):
        model = speed(calibration["inputs"], ctx, 10.0 ** log_scale)
        return float(np.sum(((model - target) / sigma) ** 2) + (log_scale / width) ** 2)

    best = minimize_scalar(cost, bounds=(-5.0 * width, 5.0 * width), method="bounded", options={"xatol": 1e-6})
    return {"v_circ_kms": speed(inputs, ctx, 10.0 ** best.x)}, {"fitted": 1}


@observable("galaxy.tully_fisher")
def tully_fisher(inputs, ctx):
    """The law at the outermost radius, with the Newtonian speed of the visible matter there."""
    mass = inputs["stellar_mass_msun"] + inputs["gas_mass_msun"]
    x = inputs["radius_outer_kpc"] / ctx.parameters["r0_kpc"]
    return {"v_flat_kms": inputs["v_baryon_outer_kms"] * math.sqrt(float(law.enhancement(x, mass, ctx)))}


@observable("galaxy.radial_acceleration")
def radial_acceleration(inputs, ctx):
    raise Abstain("the acceleration law of arXiv:gr-qc/0506021 (Eq. 54) depends on the mass and the radius separately, "
                  "not on the Newtonian acceleration alone; the eval gives only g_bar")
