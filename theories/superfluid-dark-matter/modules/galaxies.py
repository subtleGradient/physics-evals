"""Galaxies with a dark-matter superfluid: baryons, the phonon force on them, and the condensate's own gravity.

    g = g_N(baryons) + sqrt(a0 g_N(baryons))  [inside the condensate]  + G M_condensate(<r) / r^2

Light does not couple to the phonons in the original model, so a lens is the baryons plus the
condensate's mass and nothing else.

Choices the source does not make, or that are made here for want of the source:

  * the mass of a galaxy's halo.  The model says dark matter clusters as cold dark matter on large
    scales (it extends Lambda-CDM), so the halo of a galaxy of given stellar mass is taken from the
    abundance matching of theories/lambda-cdm (borrowed from the row this one extends; the numbers are
    re-declared in theory.yaml), and all of it is put in the zero-temperature condensate;
  * the phonon force is the spherical deep-regime solution sqrt(a0 g_N), applied to the Newtonian
    field of the eval's mass model point by point (as theories/mond does for its law), with no
    finite-temperature correction;
  * the condensate is not deformed by the baryons sitting in it.
"""
import math

import numpy as np
from pe_theory import Abstain, borrow, observable
from scipy.optimize import minimize_scalar

import medium

# Two pieces of Lambda-CDM's galaxy module, and no observable: the abundance-matching halo mass (a statement
# about how cold dark matter clusters, which this model keeps) and the thin-lens projection of a spherical mass.
standard = borrow("lambda-cdm", "modules/galaxies.py", only=[])

KILOMETRE = 1e3


def phonon_acceleration(g_newton, ctx):
    return np.sqrt(medium.critical_acceleration(ctx) * np.maximum(np.asarray(g_newton, dtype=float), 0.0))


def halo_gm(ctx, stellar_mass_msun, redshift=0.0):
    return ctx.constants["GM_sun"] * 10.0 ** standard.halo_log_mass(ctx, stellar_mass_msun, redshift)


def speed_kms(inputs, ctx, stellar_scale=1.0):
    """Circular speed at the radii of 'inputs'; stellar_scale multiplies both mass-to-light ratios."""
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) * KILOMETRE for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    stars = inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)
    squared = gas * np.abs(gas) + stellar_scale * stars                   # Newtonian v^2 of the visible matter
    radius = np.asarray(inputs["radius_kpc"], dtype=float) * KILOMETRE * ctx.constants["pc"]
    gm_halo = halo_gm(ctx, stellar_scale * standard.stellar_mass(inputs))
    edge, _ = medium.condensate(gm_halo, ctx)
    inside = radius < edge                                                 # phonons exist only in the condensate
    total = squared + inside * phonon_acceleration(squared / radius, ctx) * radius + gm_halo * medium.enclosed_fraction(radius / edge) / radius
    return np.sqrt(np.maximum(total, KILOMETRE ** 2)) / KILOMETRE          # a token 1 km/s where the visible matter pulls outward


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    if not ctx.calibration:
        return {"v_circ_kms": speed_kms(inputs, ctx)}
    # Part of the curve is offered: one common scale of the stellar mass-to-light ratios per galaxy,
    # within the scatter of population models.  The halo follows the stellar mass; nothing else is free.
    calibration = ctx.calibration
    target = np.asarray(calibration["targets"]["v_circ_kms"], dtype=float)
    error = np.asarray(calibration["sigma"]["v_circ_kms"], dtype=float)
    width = ctx.parameters["upsilon_scatter_dex"]

    def cost(log_scale):
        model = speed_kms(calibration["inputs"], ctx, 10.0 ** log_scale)
        return float(np.sum(((model - target) / error) ** 2) + (log_scale / width) ** 2)

    best = minimize_scalar(cost, bounds=(-5.0 * width, 5.0 * width), method="bounded", options={"xatol": 1e-6})
    return {"v_circ_kms": speed_kms(inputs, ctx, 10.0 ** best.x)}, {"fitted": 1}


@observable("galaxy.radial_acceleration")
def radial_acceleration(inputs, ctx):
    """Baryons plus the phonon force.  The condensate's own gravity depends on the galaxy, not on g_bar, and
    is left out: at the radii of rotation curves it is a small part of the total (a few per cent of V^2)."""
    g_bar = np.asarray(inputs["g_bar_m_s2"], dtype=float)
    return {"g_obs_m_s2": g_bar + phonon_acceleration(g_bar, ctx)}


@observable("galaxy.tully_fisher")
def tully_fisher(inputs, ctx):
    """The same three terms at the outermost measured radius."""
    radius = inputs["radius_outer_kpc"] * KILOMETRE * ctx.constants["pc"]
    squared = (inputs["v_baryon_outer_kms"] * KILOMETRE) ** 2
    gm_halo = halo_gm(ctx, inputs["stellar_mass_msun"], inputs["redshift"])
    edge, _ = medium.condensate(gm_halo, ctx)
    phonon = float(phonon_acceleration(squared / radius, ctx)) * radius if radius < edge else 0.0
    return {"v_flat_kms": math.sqrt(squared + phonon + gm_halo * float(medium.enclosed_fraction(radius / edge)) / radius) / KILOMETRE}


@observable("lensing.galaxy_acceleration")
def lensing_acceleration(inputs, ctx):
    """Photons feel gravity only: the lens is the baryonic point mass plus the condensate of the halo
    expected for the stellar mass, projected along the line of sight.  No phonon term."""
    g_bar = np.atleast_1d(np.asarray(inputs["g_bar_m_s2"], dtype=float))
    baryons = np.broadcast_to(np.asarray(inputs["baryonic_mass_msun"], dtype=float), g_bar.shape)
    stars = np.broadcast_to(np.asarray(inputs["stellar_mass_msun"], dtype=float), g_bar.shape)
    answer = np.empty(g_bar.shape)
    for mass in np.unique(baryons):
        chosen = baryons == mass
        gm_baryon = ctx.constants["GM_sun"] * mass
        radius = np.sqrt(gm_baryon / g_bar[chosen])                                   # projected radius, m
        gm_halo = halo_gm(ctx, float(stars[chosen][0]), inputs["redshift_lens"])
        edge, _ = medium.condensate(gm_halo, ctx)
        answer[chosen] = g_bar[chosen] * standard.lensing_ratio(radius, lambda r: 1.0 + (gm_halo / gm_baryon) * medium.enclosed_fraction(r / edge))
    return {"g_lens_m_s2": answer}


@observable("lensing.mass_ratio")
def lensing_mass_ratio(inputs, ctx):
    raise Abstain("the model predicts a ratio below 1 wherever the phonon force holds the stars but does not bend light, by an amount "
                  "that depends on the baryonic acceleration at the Einstein radius and on whether the condensate survives there; "
                  "the question gives the velocity dispersion and the redshift only")
