"""Milgrom's modified dynamics (MOND) as an algebraic law.

One postulate: the true acceleration g is a universal function of the Newtonian
acceleration g_N of the visible matter,

    g = nu(g_N / a0) g_N ,      nu(y) = 1 / (1 - exp(-sqrt(y))) ,

with one acceleration scale a0.  nu -> 1 for y >> 1 (Newton) and nu -> 1/sqrt(y)
for y << 1 (g = sqrt(a0 g_N)).  The function is the one of McGaugh, Lelli &
Schombert 2016 (Brouwer et al. 2021, Eq. 11).  For lensing the additional
assumption, standard in relativistic extensions, is that light responds to the
same potential as in general relativity with the true g.
"""
import math

import numpy as np
from pe_theory import observable
from scipy.optimize import minimize_scalar

THETA, WEIGHT = np.polynomial.legendre.leggauss(64)
THETA = math.pi * (THETA + 1.0) / 4.0           # nodes on (0, pi/2)
WEIGHT = math.pi * WEIGHT / 4.0


def nu(y):
    return 1.0 / (-np.expm1(-np.sqrt(y)))


def kpc_m(ctx):
    return 1e3 * ctx.constants["pc"]


def baryonic_speed_squared(inputs, stellar_scale=1.0):
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    stars = inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)
    return gas * np.abs(gas) + stellar_scale * stars


def speed(inputs, ctx, stellar_scale=1.0):
    """Circular speed in km/s at the radii of 'inputs'."""
    radius = np.asarray(inputs["radius_kpc"], dtype=float) * kpc_m(ctx)
    squared = np.maximum(baryonic_speed_squared(inputs, stellar_scale), 1.0) * 1e6       # (m/s)^2; token 1 km/s where the pull is outward
    g_newton = squared / radius
    return np.sqrt(nu(g_newton / ctx.parameters["a0_m_s2"]) * squared) / 1e3


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    if not ctx.calibration:
        return {"v_circ_kms": speed(inputs, ctx)}
    # With calibration data: one number per galaxy, a common scale of the stellar
    # mass-to-light ratios, with the population-synthesis scatter as a prior.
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
    g_bar = np.asarray(inputs["g_bar_m_s2"], dtype=float)
    return {"g_obs_m_s2": nu(g_bar / ctx.parameters["a0_m_s2"]) * g_bar}


@observable("galaxy.tully_fisher")
def tully_fisher(inputs, ctx):
    """The law g = nu(g_N / a0) g_N at the outermost measured radius, from the Newtonian pull of the
    visible matter there.  Far outside an isolated mass this tends to V^4 = a0 G M; real curves are
    measured at a finite radius of a disk, where that limit is some ten per cent off in speed."""
    radius = inputs["radius_outer_kpc"] * kpc_m(ctx)
    squared = (inputs["v_baryon_outer_kms"] * 1e3) ** 2
    return {"v_flat_kms": math.sqrt(float(nu(squared / radius / ctx.parameters["a0_m_s2"])) * squared) / 1e3}


def lensing_ratio(x, enclosed):
    """4 G DeltaSigma(R) / g_N(R) for a spherical lens, R = x in the units of 'enclosed'.

    enclosed(r) is the apparent (dynamical) mass within r in units of the true
    point mass.  Thin-lens projection with r = R / sin(theta):
        M_2D(R) = M(R) + Int M'(r) (1 - cos) R cos / sin^2 dtheta
        pi R^2 Sigma(R) = (R / 2) Int M'(r) dtheta
    and 4 G DeltaSigma = (4 / pi) (G / R^2) (M_2D - pi R^2 Sigma).
    """
    x = np.atleast_1d(np.asarray(x, dtype=float))[:, None]
    r = x / np.sin(THETA)[None, :]
    step = 1e-4
    slope = (enclosed(r * (1.0 + step)) - enclosed(r * (1.0 - step))) / (2.0 * step * r)
    cosine, sine = np.cos(THETA)[None, :], np.sin(THETA)[None, :]
    projected = enclosed(x[:, 0]) + np.sum(WEIGHT * slope * (1.0 - cosine) * x * cosine / sine ** 2, axis=1)
    column = 0.5 * x[:, 0] * np.sum(WEIGHT * slope, axis=1)
    return (4.0 / math.pi) * (projected - column)


@observable("lensing.galaxy_acceleration")
def lensing_acceleration(inputs, ctx):
    """Point-mass lens.  In units of r_M = sqrt(G M / a0) the apparent mass is nu(1 / x^2) M."""
    g_bar = np.asarray(inputs["g_bar_m_s2"], dtype=float)
    x = 1.0 / np.sqrt(g_bar / ctx.parameters["a0_m_s2"])
    return {"g_lens_m_s2": g_bar * lensing_ratio(x, lambda r: nu(1.0 / r ** 2))}


@observable("lensing.mass_ratio")
def lensing_mass_ratio(inputs, ctx):
    """By the assumption stated at the top, light follows the potential of g as in general relativity,
    so the lensing mass equals the dynamical mass whatever the value of g."""
    return {"lensing_to_dynamical_mass_ratio": np.ones(len(inputs["sigma_star_kms"]))}
