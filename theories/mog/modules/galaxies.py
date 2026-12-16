"""MOG / STVG in the weak field: Newton times a Yukawa factor.

    g(r) = g_N(r) F(r),    F(r) = 1 + alpha - alpha (1 + mu r) exp(-mu r)

(Moffat & Rahvar 2013, their Eq. for the point-mass acceleration, cited from memory; alpha = 8.89,
mu = 0.042 kpc^-1 declared in theory.yaml as fitted by them).  F -> 1 for mu r << 1 (Newton with G_N),
F -> 1 + alpha far outside: a stronger G at large distance instead of dark matter.

Approximation, declared in the manifest: F is the point-mass factor, applied here to the Newtonian
acceleration of the visible matter at each radius.  The exact MOG field of an extended disk is the
integral of the Yukawa kernel over the mass distribution; the evals give Newtonian speeds, not
densities, so the point-mass factor stands in.  For lensing, MOG bends light in the same enhanced
potential (Moffat & Toth 2009), so the apparent mass inside r is M F(r) and the thin-lens projection
is the SDK's (pe_lensing).
"""
import math

import numpy as np
from pe_lensing import lensing_ratio
from pe_theory import Abstain, observable
from scipy.optimize import minimize_scalar


def yukawa_factor(r_kpc, ctx):
    """F(r) = 1 + alpha - alpha (1 + mu r) exp(-mu r), r in kpc."""
    x = ctx.parameters["mu_mog_kpc"] * np.asarray(r_kpc, dtype=float)
    return 1.0 + ctx.parameters["alpha_mog"] * (1.0 - (1.0 + x) * np.exp(-x))


def baryonic_speed_squared(inputs, stellar_scale=1.0):
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    stars = inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)
    return gas * np.abs(gas) + stellar_scale * stars


def speed(inputs, ctx, stellar_scale=1.0):
    """Circular speed, km/s: v^2 = v_N^2 F(r)."""
    squared = np.maximum(baryonic_speed_squared(inputs, stellar_scale), 1.0)      # token 1 km/s where the net pull is outward
    return np.sqrt(yukawa_factor(inputs["radius_kpc"], ctx) * squared)


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    if not ctx.calibration:
        return {"v_circ_kms": speed(inputs, ctx)}
    # Calibration data offered: one number per galaxy, the common scale of the stellar mass-to-light
    # ratios, with the population-synthesis scatter as a prior (the procedure of theories/mond).
    calibration = ctx.calibration
    target = np.asarray(calibration["targets"]["v_circ_kms"], dtype=float)
    sigma = np.asarray(calibration["sigma"]["v_circ_kms"], dtype=float)
    width = ctx.parameters["upsilon_scatter_dex"]

    def cost(log_scale):
        model = speed(calibration["inputs"], ctx, 10.0 ** log_scale)
        return float(np.sum(((model - target) / sigma) ** 2) + (log_scale / width) ** 2)

    best = minimize_scalar(cost, bounds=(-5.0 * width, 5.0 * width), method="bounded", options={"xatol": 1e-6})
    return {"v_circ_kms": speed(inputs, ctx, 10.0 ** best.x)}, {"fitted": 1}


@observable("galaxy.radial_acceleration")
def radial_acceleration(inputs, ctx):
    raise Abstain("MOG's acceleration is g_N times a factor of the radius, not of g_N alone; the binned relation gives no radius")


@observable("galaxy.tully_fisher")
def tully_fisher(inputs, ctx):
    """v_flat^2 = v_baryon^2 F(r) at the outermost measured radius."""
    squared = inputs["v_baryon_outer_kms"] ** 2
    return {"v_flat_kms": math.sqrt(float(yukawa_factor(inputs["radius_outer_kpc"], ctx)) * squared)}


@observable("lensing.galaxy_acceleration")
def lensing_acceleration(inputs, ctx):
    """Point-mass lens of apparent mass M F(r); R from g_bar = G M / R^2.  Units of kpc in the projection."""
    g_bar = np.asarray(inputs["g_bar_m_s2"], dtype=float)
    gm = ctx.constants["GM_sun"] * np.broadcast_to(np.asarray(inputs["baryonic_mass_msun"], dtype=float), g_bar.shape)
    radius_kpc = np.sqrt(gm / g_bar) / (1e3 * ctx.constants["pc"])
    return {"g_lens_m_s2": g_bar * lensing_ratio(radius_kpc, lambda r: yukawa_factor(r, ctx))}


@observable("lensing.mass_ratio")
def lensing_mass_ratio(inputs, ctx):
    """Light and matter respond to the same enhanced potential: the lensing mass is the dynamical mass."""
    return {"lensing_to_dynamical_mass_ratio": np.ones(len(inputs["sigma_star_kms"]))}
