"""Moffat's scalar-tensor-vector gravity (STVG, "MOG") in galaxies: the 2005 acceleration law.

Source on this machine: J. W. Moffat, arXiv:gr-qc/0506021, Sect. 3, Eqs. (51)-(59), pp.9-10.  A test body near a
mass M feels Newtonian gravity with an enhanced constant G_inf = G_N (1 + sqrt(M0/M)) minus a repulsive Yukawa
force of range r0 carried by a massive vector field:

    a(r) = -(G_N M / r^2) { 1 + sqrt(M0 / M) [ 1 - exp(-r/r0) (1 + r/r0) ] }                         (54)

"We can generalize this to the case of a mass distribution by replacing the factor G0 M/r^2 in (54) by
G0 M(r)/r^2" (p.9), so that the circular speed is

    v^2(r) = v_N^2(r) { 1 + sqrt(M0 / M) [ 1 - exp(-r/r0) (1 + r/r0) ] }                             (55)

with v_N the Newtonian speed of the visible matter and M its total mass.  M0 and r0 are "fixed universally for
all LSB and HSB galaxies" at the printed values of Eq. (59); the strength of the Yukawa term "is based on
phenomenology and is not at present derivable from the STVG action" (p.9).  For r >> r0 the law is Newton's
again with G_inf: rotation curves eventually fall (Brownstein & Moffat 2007, p.2), unlike MOND's.

Light (Sect. 6, Eq. 75): the bending angle is (2/c^2) times the integral of the transverse acceleration a of
Eq. (54) along the ray, the general-relativistic rule applied to the modified acceleration.  A lens therefore
acts on light as the apparent mass M(r) G(r)/G_N acts in general relativity, and the mass that bends light
is the mass that holds the stars.
"""
import math

import numpy as np
from pe_theory import Abstain, observable
from scipy.optimize import minimize_scalar

THETA, WEIGHT = np.polynomial.legendre.leggauss(64)
THETA = math.pi * (THETA + 1.0) / 4.0           # nodes on (0, pi/2)
WEIGHT = math.pi * WEIGHT / 4.0


def yukawa_shape(x):
    """1 - exp(-x) (1 + x), written so that it keeps its digits at small x (it starts as x^2/2)."""
    x = np.asarray(x, dtype=float)
    return -np.expm1(-x) - x * np.exp(-x)


def enhancement(radius_kpc, mass_msun, ctx):
    """G(r) / G_N of Eq. (58)."""
    strength = np.sqrt(ctx.parameters["M0_msun"] / mass_msun)
    return 1.0 + strength * yukawa_shape(np.asarray(radius_kpc, dtype=float) / ctx.parameters["r0_kpc"])


def total_mass_msun(inputs, stellar_scale=1.0):
    giga = 1e9
    bulge = inputs["bulge_luminosity_1e9lsun"]
    stars = inputs["upsilon_disk"] * (inputs["luminosity_1e9lsun"] - bulge) + inputs["upsilon_bulge"] * bulge
    return giga * (stellar_scale * stars + inputs["helium_factor"] * inputs["hi_mass_1e9msun"])


def newtonian_speed_squared(inputs, stellar_scale=1.0):
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    stars = inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)
    return np.maximum(gas * np.abs(gas) + stellar_scale * stars, 1.0)       # token 1 km/s where the net pull is outward


def speed(inputs, ctx, stellar_scale=1.0):
    boost = enhancement(inputs["radius_kpc"], total_mass_msun(inputs, stellar_scale), ctx)
    return np.sqrt(newtonian_speed_squared(inputs, stellar_scale) * boost)


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    if not ctx.calibration:
        return {"v_circ_kms": speed(inputs, ctx)}
    # With calibration data: one stellar mass-to-light scale per galaxy, which is what the source fits
    # ("only the mass-to-light ratio is employed", p.10), with the population-synthesis scatter as a prior.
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
    """Eq. (55) at the radius asked, with M the stellar plus gas mass."""
    mass = inputs["stellar_mass_msun"] + inputs["gas_mass_msun"]
    boost = float(enhancement(inputs["radius_outer_kpc"], mass, ctx))
    return {"v_flat_kms": inputs["v_baryon_outer_kms"] * math.sqrt(boost)}


@observable("galaxy.radial_acceleration")
def radial_acceleration(inputs, ctx):
    raise Abstain("out of scope: Eq. (54) depends on the mass and on the radius separately (through M0 and r0); the "
                  "Newtonian acceleration alone, which is all this question gives, does not fix the answer")


def lensing_ratio(x, strength):
    """4 G DeltaSigma(R) / g_N(R) for a point mass whose apparent mass within r is m(r) = 1 + strength * shape(r),
    R = x in units of r0.  Thin lens, r = R / sin(theta):
        M_2D(R) = m(R) + Int m'(r) (1 - cos) R cos / sin^2 dtheta,     pi R^2 Sigma(R) = (R / 2) Int m'(r) dtheta,
        4 G DeltaSigma = (4 / pi) (G / R^2) (M_2D - pi R^2 Sigma),     m'(r) = strength * r exp(-r).
    """
    x = np.asarray(x, dtype=float)[:, None]
    strength = np.asarray(strength, dtype=float)[:, None]
    r = x / np.sin(THETA)[None, :]
    slope = strength * r * np.exp(-r)
    cosine, sine = np.cos(THETA)[None, :], np.sin(THETA)[None, :]
    projected = 1.0 + strength[:, 0] * yukawa_shape(x[:, 0]) + np.sum(WEIGHT * slope * (1.0 - cosine) * x * cosine / sine ** 2, axis=1)
    column = 0.5 * x[:, 0] * np.sum(WEIGHT * slope, axis=1)
    return (4.0 / math.pi) * (projected - column)


@observable("lensing.galaxy_acceleration")
def lensing_acceleration(inputs, ctx):
    """Point-mass lens of the baryonic mass given; the radius of each point follows from g_bar = G M / R^2."""
    g_bar = np.asarray(inputs["g_bar_m_s2"], dtype=float)
    mass = np.asarray(inputs["baryonic_mass_msun"], dtype=float) * np.ones_like(g_bar)
    kiloparsec = 1e3 * ctx.constants["pc"]
    radius_kpc = np.sqrt(ctx.constants["GM_sun"] * mass / g_bar) / kiloparsec
    strength = np.sqrt(ctx.parameters["M0_msun"] / mass)
    return {"g_lens_m_s2": g_bar * lensing_ratio(radius_kpc / ctx.parameters["r0_kpc"], strength)}


@observable("lensing.mass_ratio")
def lensing_mass_ratio(inputs, ctx):
    """Eq. (75): light is bent by the acceleration field of Eq. (54) under the general-relativistic rule, so the
    lensing mass equals the dynamical mass whatever the enhancement is."""
    return {"lensing_to_dynamical_mass_ratio": np.ones(len(inputs["sigma_star_kms"]))}
