"""Galactic sector of the fork: the manuscripts' two zones joined by one smooth law.

The frozen extraction (theories/asymmetric-tensor/modules/galaxies.py) implements the text as
written: a0(z) = c^2 / (2 pi R_h0 (1 + z)), Newtonian rotation of the baryons inside
r_t = sqrt(G M_bar / a0), the rigid plug flow v^4 = a0 G M_bar outside, with the switch abrupt
(Preprint Sect. 11.6, steps 7 and 9; permalinks in the frozen module).  Every reading of that
abrupt switch fails the SPARC rotation curves (median chi^2/n from 5 to 7.5, frozen README).

What this fork changes, and nothing else in this sector:

  1. The two zones are the limits of ONE relation between the pull of the medium g and the
     Newtonian pull of the visible matter g_N at the same point,

         g^4 = g_N^2 (g^2 + a0^2),   i.e.   g = nu(g_N / a0) g_N,
         nu(y) = sqrt((1 + sqrt(1 + 4 / y^2)) / 2),

     with g -> g_N where g_N >> a0 (the slipping, Newtonian zone) and g^2 -> a0 g_N, that is
     v^4 = a0 G M, where g_N << a0 (the plug flow).  a0 is the model's own yield acceleration,
     tied to the Hubble radius; no number is added.  The form of nu was chosen among four
     parameter-free candidates on the dev split of galaxies/sparc-rotation-curves
     (derivations/choose_interpolation.out) and is declared as a charge in theory.yaml.
     Among the candidates it has the lowest pooled chi^2; the one with the lowest median
     (the quadrature form sqrt(1 + 1/y)) leaves a constant extra pull a0/2 in the solar system,
     which the original passes as a null and the fork must keep passing.  In the limit
     g_N >> a0 this nu leaves an extra pull a0^2 / (2 g_N): 1e-18 m/s^2 at the Earth.
  2. The law is applied point by point, with the Newtonian pull of the visible matter at each
     radius (the local reading that the frozen README lists as "pointwise"), not with one
     transition radius per galaxy from the total mass.
  3. Lensing keeps the refractive-index picture - a ray is bent by the transverse gradient of
     n = 1 + 2 |Phi| / c^2 - with Phi the potential of the SAME pull g that moves matter, in place
     of the text's second, cylindrical index with its shear ring at R_max = v / H0.  The thin-lens
     projection of a spherical lens is the SDK's (sdk/python/pe_lensing.py, theory-neutral).

  4. Where an eval offers the inner half of a rotation curve as calibration data
     (galaxies/sparc-outer-from-inner), one number per galaxy is fitted to it: a common scale of the
     stellar mass-to-light ratios, with the population-synthesis scatter (0.1 dex, a measured width
     declared in the manifest) as a prior.  This is the procedure of theories/mond/modules/galaxies.py,
     rewritten here; the harness counts the fit (reported as fitted = 1).  Without calibration data
     nothing is fitted, as in the original.
"""
import math

import numpy as np
from pe_lensing import lensing_ratio
from pe_theory import observable
from scipy.optimize import minimize_scalar


def yield_acceleration(ctx, redshift=0.0):
    """a0(z) = c^2 / (2 pi R_h0 (1 + z)), the model's own (Preprint L1677), unchanged."""
    hubble_radius = ctx.parameters["R_h0_mpc"] * 1e6 * ctx.constants["pc"]
    return ctx.constants["c"] ** 2 / (2.0 * math.pi * hubble_radius * (1.0 + redshift))


def nu(y):
    """g / g_N as a function of y = g_N / a0: the root of g^4 = g_N^2 (g^2 + a0^2)."""
    y = np.asarray(y, dtype=float)
    return np.sqrt((1.0 + np.sqrt(1.0 + 4.0 / (y * y))) / 2.0)


def kpc_m(ctx):
    return 1e3 * ctx.constants["pc"]


def newtonian_speed_squared(inputs, stellar_scale=1.0):
    """V^2 of the visible matter, (km/s)^2, at the adopted mass-to-light ratios (as in the original),
    the stellar part scaled by stellar_scale (1 unless calibration data are offered)."""
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    stars = inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)
    return gas * np.abs(gas) + stellar_scale * stars


def speed(inputs, ctx, stellar_scale=1.0):
    """Circular speed, km/s, from the pull g = nu(g_N / a0) g_N at each radius."""
    radius = np.asarray(inputs["radius_kpc"], dtype=float) * kpc_m(ctx)
    squared = np.maximum(newtonian_speed_squared(inputs, stellar_scale), 1.0) * 1e6     # (m/s)^2; token 1 km/s where the net pull is outward
    return np.sqrt(nu(squared / radius / yield_acceleration(ctx)) * squared) / 1e3


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    if not ctx.calibration:
        return {"v_circ_kms": speed(inputs, ctx)}
    # Calibration data offered: one number per galaxy, the common scale of the stellar mass-to-light
    # ratios, with the population-synthesis scatter as a prior (point 4 of the module docstring).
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
    return {"g_obs_m_s2": nu(g_bar / yield_acceleration(ctx)) * g_bar}


@observable("galaxy.tully_fisher")
def tully_fisher(inputs, ctx):
    """The same law at the outermost measured radius, from the Newtonian pull of the visible matter
    there.  Far outside an isolated mass it tends to the text's v^4 = a0(z) G M_bar; at the finite
    radius of a real disk it is below that plateau by the amount the law says."""
    radius = inputs["radius_outer_kpc"] * kpc_m(ctx)
    squared = (inputs["v_baryon_outer_kms"] * 1e3) ** 2
    a0 = yield_acceleration(ctx, inputs["redshift"])
    return {"v_flat_kms": math.sqrt(float(nu(squared / radius / a0)) * squared) / 1e3}


@observable("lensing.galaxy_acceleration")
def lensing_acceleration(inputs, ctx):
    """Point-mass lens in the refractive-index picture, n - 1 = 2 |Phi| / c^2 with grad Phi = -g.
    In units of r_M = sqrt(G M / a0) the apparent mass inside r is nu(1 / x^2) M; the transverse
    gradient of n integrated through the lens is the thin-lens projection of that mass."""
    g_bar = np.asarray(inputs["g_bar_m_s2"], dtype=float)
    a0 = yield_acceleration(ctx, inputs["redshift_lens"])
    x = 1.0 / np.sqrt(g_bar / a0)
    return {"g_lens_m_s2": g_bar * lensing_ratio(x, lambda r: nu(1.0 / r ** 2))}


@observable("lensing.mass_ratio")
def lensing_mass_ratio(inputs, ctx):
    """Unchanged from the original: the isotropic index n = (1 - 2 G M / (r c^2))^-1 bends a ray by
    4 G M / (b c^2) for the same M that moves matter; in a dispersion-supported galaxy, where
    g_N >> a0, the law above is Newtonian and the ratio is 1."""
    return {"lensing_to_dynamical_mass_ratio": np.ones(len(inputs["sigma_star_kms"]))}
