"""The material constants of the medium, shared by every module.

Two fitted numbers serve the whole theory: Omega_m and H0.  Everything else
here is computed from them and from measured constants.
"""
import math

import numpy as np


def hubble_rate_si(ctx):
    """H0 in 1/s."""
    megaparsec = 1e6 * ctx.constants["pc"]
    return ctx.parameters["H0_km_s_mpc"] * 1e3 / megaparsec


def equilibrium_tension(ctx):
    """Lambda, the medium's equilibrium tension as a curvature, 1/m^2:  Lambda = 3 (1 - Omega_m) H0^2 / c^2."""
    return 3.0 * (1.0 - ctx.parameters["Omega_m"]) * hubble_rate_si(ctx) ** 2 / ctx.constants["c"] ** 2


def critical_acceleration(ctx):
    """a0 of postulate P6, tied to the equilibrium tension:  a0 = c^2 sqrt(Lambda / 3) / (2 pi)."""
    return ctx.constants["c"] ** 2 * math.sqrt(equilibrium_tension(ctx) / 3.0) / (2.0 * math.pi)


def response(y):
    """P6: nu(y) = 1 / (1 - exp(-sqrt(y))):  1 for y >> 1 (Newton), y^-1/2 for y << 1 (scale-free)."""
    return 1.0 / -np.expm1(-np.sqrt(np.maximum(y, np.finfo(float).tiny)))


def boosted(g_newton, ctx):
    """The acceleration that the medium's response turns the Newtonian one into."""
    g_newton = np.asarray(g_newton, dtype=float)
    return g_newton * response(np.abs(g_newton) / critical_acceleration(ctx))


def excess(g_newton, ctx):
    """boosted - Newtonian, computed without cancellation:  g_N exp(-sqrt y) / (1 - exp(-sqrt y))."""
    g_newton = np.asarray(g_newton, dtype=float)
    root = np.sqrt(np.maximum(np.abs(g_newton) / critical_acceleration(ctx), np.finfo(float).tiny))
    return g_newton * np.exp(-root) / -np.expm1(-root)
