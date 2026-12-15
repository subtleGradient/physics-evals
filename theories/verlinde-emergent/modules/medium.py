"""Verlinde's emergent gravity in the form tested by Brouwer et al. 2021 (arXiv:2106.11677, Sect. 2.4).

The dark-energy medium responds elastically to baryonic matter.  For a static, spherically
symmetric and isolated baryonic mass distribution M_B(r) the response acts as an apparent dark
matter (ADM) distribution M_D(r) with

    M_D(r)^2 = (c H0 r^2 / 6 G) d[M_B(r) r]/dr                     (their Eq. 14)

and the total acceleration is G (M_B + M_D) / r^2.  For a point mass this is

    g = g_B + sqrt(a0 g_B) ,      a0 = c H0 / 6                      (their Eqs. 16-17)

Stated regime: "the current EG theory is only valid in the acceleration range g_bar < a0".
No number besides H0.
"""
import numpy as np


def acceleration_scale(ctx):
    """a0 = c H0 / 6, m/s^2."""
    megaparsec = 1e6 * ctx.constants["pc"]
    return ctx.constants["c"] * (ctx.parameters["H0_km_s_mpc"] * 1e3 / megaparsec) / 6.0


def point_mass_response(g_baryon, ctx):
    """Acceleration of the apparent dark matter around a point mass, sqrt(a0 g_B)."""
    return np.sqrt(acceleration_scale(ctx) * np.maximum(np.asarray(g_baryon, dtype=float), 0.0))


def extended_response(radius_m, gm_enclosed, ctx):
    """Acceleration G M_D / r^2 of the apparent dark matter of Eq. 14 on a grid of radii.

    gm_enclosed is G M_B(r) in m^3/s^2 at the radii radius_m (ascending).  The derivative
    d[M_B r]/dr is taken by second-order differences on the grid; with a single radius the mass is
    taken as enclosed (point mass).  Where M_B r decreases outward, which a spherical distribution
    of positive mass cannot do but the Newtonian field of a disc can, the response is set to zero.
    """
    radius_m, gm_enclosed = np.asarray(radius_m, dtype=float), np.asarray(gm_enclosed, dtype=float)
    moment = gm_enclosed * radius_m
    slope = np.gradient(moment, radius_m) if radius_m.size > 1 else moment / radius_m
    return np.sqrt(acceleration_scale(ctx) * np.maximum(slope, 0.0)) / radius_m


def outside_regime(g_baryon, ctx):
    """True where the baryonic acceleration exceeds a0 and the paper's formula is not claimed to hold."""
    return np.asarray(g_baryon, dtype=float) > acceleration_scale(ctx)
