"""Galaxies in the standard model: Newtonian gravity (the weak-field limit of
general relativity) from the visible matter plus a cold-dark-matter halo.

The halo is a Navarro-Frenk-White (NFW) profile with two numbers, the mass M200
inside the radius whose mean density is 200 times critical, and the
concentration c.  Lambda-CDM predicts both statistically:

  * halo mass from the stellar mass by abundance matching, in the fitted form
    of Genzel et al. 2020 (arXiv:2006.03046, Eq. A13, fit to Moster et al. 2018);
  * concentration c = c0 (1 + z)^e (ibid., Appendix A.1: an average of
    published concentration relations, without mass dependence).

Without data on a galaxy those relations give the prediction.  When an eval
offers calibration data, the halo and one stellar mass-to-light scale are
fitted to it per galaxy with the relations as priors, which is what is done in
practice.  No adiabatic contraction, no gas in the halo, spherical halo.
Light is deflected by the total Newtonian potential with the full relativistic
factor (the projection is done numerically for the spherical lens).
"""
import math

import numpy as np
from pe_theory import Abstain, observable
from scipy.optimize import least_squares

THETA, WEIGHT = np.polynomial.legendre.leggauss(64)
THETA = 0.25 * math.pi * (THETA + 1.0)          # nodes on (0, pi/2)
WEIGHT = 0.25 * math.pi * WEIGHT


def mu(y):
    """NFW mass function: M(<r) is proportional to mu(r / r_s)."""
    return np.log1p(y) - y / (1.0 + y)


def hubble_rate(ctx, redshift):
    """H(z) in 1/s for flat Lambda-CDM (radiation neglected)."""
    h0 = ctx.parameters["H0_km_s_mpc"] * 1e3 / (1e6 * ctx.constants["pc"])
    omega_m = ctx.parameters["Omega_m"]
    return h0 * math.sqrt(omega_m * (1.0 + redshift) ** 3 + 1.0 - omega_m)


def halo_log_mass(ctx, stellar_mass_msun, redshift):
    """log10 of the halo mass in solar masses from the stellar mass (Genzel et al. 2020, Eq. A13)."""
    p = ctx.parameters
    u = redshift / (1.0 + redshift)
    ratio = stellar_mass_msun / p["smhm_pivot_mstar_msun"]
    a = p["smhm_norm"] + p["smhm_norm_z"] * u
    b = p["smhm_slope_low"] + p["smhm_slope_low_z"] * u
    c = p["smhm_slope_high"] + p["smhm_slope_high_z"] * u + p["smhm_slope_high_zz"] * u * u
    return math.log10(0.5 * stellar_mass_msun) + a + math.log10(ratio ** b + ratio ** c)


def halo_log_concentration(ctx, redshift):
    return math.log10(ctx.parameters["conc_z0"]) + ctx.parameters["conc_z_exponent"] * math.log10(1.0 + redshift)


def halo_speed_squared(ctx, radius_kpc, log_mass, log_c, redshift=0.0):
    """NFW circular speed squared in (km/s)^2 at radius_kpc."""
    gm = ctx.constants["GM_sun"] * 10.0 ** log_mass
    c = 10.0 ** log_c
    r200 = (gm / (1e2 * hubble_rate(ctx, redshift) ** 2)) ** (1.0 / 3.0)
    radius = np.asarray(radius_kpc, dtype=float) * 1e3 * ctx.constants["pc"]
    return gm * mu(c * radius / r200) / (radius * mu(c)) / 1e6


def baryonic_speed_squared(inputs, stellar_scale=1.0):
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    stars = inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)
    return gas * np.abs(gas) + stellar_scale * stars


def stellar_mass(inputs):
    bulge = inputs["bulge_luminosity_1e9lsun"]
    return 1e9 * (inputs["upsilon_disk"] * (inputs["luminosity_1e9lsun"] - bulge) + inputs["upsilon_bulge"] * bulge)


def total_speed(ctx, inputs, log_mass, log_c, log_scale=0.0):
    squared = baryonic_speed_squared(inputs, 10.0 ** log_scale) + halo_speed_squared(ctx, inputs["radius_kpc"], log_mass, log_c)
    return np.sqrt(np.maximum(squared, 1.0))


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    p = ctx.parameters
    mass0 = halo_log_mass(ctx, stellar_mass(inputs), 0.0)
    conc0 = halo_log_concentration(ctx, 0.0)
    if not ctx.calibration:
        # The halo Lambda-CDM expects for this stellar mass.  Stated uncertainty: the
        # spread between published concentration relations; the scatter of halo mass at
        # fixed stellar mass is not included (no value for it is recorded in this repository).
        central = total_speed(ctx, inputs, mass0, conc0)
        spread = p["conc_scatter_dex"]
        sigma = 0.5 * np.abs(total_speed(ctx, inputs, mass0, conc0 + spread) - total_speed(ctx, inputs, mass0, conc0 - spread))
        return {"v_circ_kms": central}, {"sigma": {"v_circ_kms": sigma}}
    calibration = ctx.calibration
    target = np.asarray(calibration["targets"]["v_circ_kms"], dtype=float)
    error = np.asarray(calibration["sigma"]["v_circ_kms"], dtype=float)

    def residuals(x):
        model = total_speed(ctx, calibration["inputs"], x[0], x[1], x[2])
        priors = [(x[0] - mass0) / p["halo_mass_prior_dex"], (x[1] - conc0) / p["halo_conc_prior_dex"],
                  x[2] / p["upsilon_scatter_dex"]]
        return np.concatenate([(model - target) / error, priors])

    best = least_squares(residuals, [mass0, conc0, 0.0], bounds=([mass0 - 3.0, conc0 - 1.0, -0.5], [mass0 + 3.0, conc0 + 1.0, 0.5]))
    return {"v_circ_kms": total_speed(ctx, inputs, *best.x)}, {"fitted": 3}


@observable("galaxy.radial_acceleration")
def radial_acceleration(inputs, ctx):
    raise Abstain("Lambda-CDM has no law g_obs(g_bar): the relation is an average over a galaxy population "
                  "(halo masses, concentrations, sizes) that the question does not specify")


@observable("galaxy.tully_fisher")
def tully_fisher(inputs, ctx):
    """Speed at the outermost measured radius: visible matter plus the halo expected for the stellar mass."""
    z = inputs["redshift"]
    log_mass = halo_log_mass(ctx, inputs["stellar_mass_msun"], z)
    log_c = halo_log_concentration(ctx, z)
    radius = inputs["radius_outer_kpc"]
    baryons = inputs["v_baryon_outer_kms"] ** 2

    def speed(log_conc):
        return math.sqrt(baryons + float(halo_speed_squared(ctx, radius, log_mass, log_conc, z)))

    spread = ctx.parameters["conc_scatter_dex"]
    return {"v_flat_kms": speed(log_c)}, {"sigma": {"v_flat_kms": 0.5 * abs(speed(log_c + spread) - speed(log_c - spread))}}


def lensing_ratio(x, enclosed):
    """4 G DeltaSigma(R) / (G M / R^2) for a spherical lens; 'enclosed(r)' is M(<r) / M, x = R in the same unit as r.

    Thin-lens projection with r = R / sin(theta):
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
    """Baryons as a point mass plus the NFW halo expected for the stellar mass, one halo per lens (no neighbours,
    no mean cosmic density: the 'two-halo term' is left out, which matters beyond the virial radius)."""
    g_bar = np.atleast_1d(np.asarray(inputs["g_bar_m_s2"], dtype=float))
    baryons = np.broadcast_to(np.asarray(inputs["baryonic_mass_msun"], dtype=float), g_bar.shape)
    stars = np.broadcast_to(np.asarray(inputs["stellar_mass_msun"], dtype=float), g_bar.shape)
    z = inputs["redshift_lens"]
    log_c = halo_log_concentration(ctx, z)
    hubble = hubble_rate(ctx, z)
    spread = ctx.parameters["conc_scatter_dex"]
    central, low, high = (np.empty(g_bar.shape) for _ in range(3))
    for mass in np.unique(baryons):
        chosen = baryons == mass
        gm_baryon = ctx.constants["GM_sun"] * mass
        radius = np.sqrt(gm_baryon / g_bar[chosen])                               # projected radius, m
        gm_halo = ctx.constants["GM_sun"] * 10.0 ** halo_log_mass(ctx, float(stars[chosen][0]), z)
        r200 = (gm_halo / (1e2 * hubble ** 2)) ** (1.0 / 3.0)
        for store, log_conc in ((central, log_c), (low, log_c - spread), (high, log_c + spread)):
            c = 10.0 ** log_conc
            store[chosen] = g_bar[chosen] * lensing_ratio(radius, lambda r, c=c: 1.0 + (gm_halo / gm_baryon) * mu(c * r / r200) / mu(c))
    return {"g_lens_m_s2": central}, {"sigma": {"g_lens_m_s2": 0.5 * np.abs(high - low)}}


@observable("lensing.mass_ratio")
def lensing_mass_ratio(inputs, ctx):
    """Light is deflected by the sum of the two metric potentials, which are equal for slowly moving
    matter (post-Newtonian gamma = 1), so the mass that bends light is the mass that binds the stars.
    Dark matter contributes equally to both and drops out of the ratio."""
    return {"lensing_to_dynamical_mass_ratio": np.ones(len(inputs["sigma_star_kms"]))}
