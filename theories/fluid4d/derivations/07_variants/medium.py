"""Variant laws for derivations/07_one_medium_attempt.py.  NOT part of the theory: the theory cannot read derivations/.

One dark component, with the numbers of the cosmology cells (Omega_m, H0) and the baryon density the
cosmology evals supply.  Around a galaxy it does up to three things, switched by parameters:

  law         'bose'      the response of version 0.4, g = g_N / (1 - exp(-sqrt(g_N / a0)))
              'additive'  the phonon force of a condensate with P ~ X^(3/2) whose phase couples linearly to
                          visible matter (Berezhiani and Khoury 2015):  g = g_N + sqrt(a0 g_N), no choice left
              'none'      no response at all: Newton from whatever mass is there
  light       'follows'   light bends as matter falls (one metric; for a phonon force this needs the disformal
                          coupling with the tuned factor 2 of Berezhiani and Khoury's Eq. 109-113)
              'blind'     light feels gravity only, not the phonon force (the model as published)
  halo_share  s in [0, 1]: the part of the dark mass that cosmology allots to the galaxy's visible matter,
              (Omega_m - Omega_b) / Omega_b times it, that sits inside the radius in question.  The profile is not
              derived; s = 0 and s = 1 bound every profile that holds no more than the cosmic share.
  tracer      'matter' or 'light': what the eval at hand measured (set by the runner per eval).
"""
import math

import numpy as np

TINY = np.finfo(float).tiny


def hubble_rate_si(ctx):
    return ctx.parameters["H0_km_s_mpc"] * 1e3 / (1e6 * ctx.constants["pc"])


def critical_acceleration(ctx):
    tension = 3.0 * (1.0 - ctx.parameters["Omega_m"]) * hubble_rate_si(ctx) ** 2 / ctx.constants["c"] ** 2
    return ctx.constants["c"] ** 2 * math.sqrt(tension / 3.0) / (2.0 * math.pi)


def dark_to_visible(ctx):
    omega_b = ctx.parameters["omega_b_h2"] / (ctx.parameters["H0_km_s_mpc"] / 100.0) ** 2
    return (ctx.parameters["Omega_m"] - omega_b) / omega_b


def response_excess(y, ctx):
    """(extra pull of the response) / g_N as a function of y = g_N / a0."""
    root = np.sqrt(np.maximum(y, TINY))
    if ctx.parameters["law"] == "none":
        return 0.0 * root
    if ctx.parameters["law"] == "additive":
        return 1.0 / root
    return np.exp(-root) / -np.expm1(-root)


def apparent_ratio(y, ctx, tracer):
    """(acceleration of the tracer) / g_N."""
    halo = ctx.parameters["halo_share"] * dark_to_visible(ctx)
    if tracer == "light" and ctx.parameters["light"] == "blind":
        return 1.0 + halo + 0.0 * np.asarray(y, dtype=float)
    return 1.0 + halo + response_excess(np.asarray(y, dtype=float), ctx)


def acceleration(g_newton, ctx, tracer=None):
    g_newton = np.asarray(g_newton, dtype=float)
    return g_newton * apparent_ratio(np.abs(g_newton) / critical_acceleration(ctx), ctx, tracer or ctx.parameters["tracer"])
