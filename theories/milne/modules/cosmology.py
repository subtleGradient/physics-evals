"""Milne: empty, open, coasting.  E(z) = 1 + z with Omega_k = 1, no shape parameter.

Transverse distance (c/H0) sinh(ln(1 + z)), luminosity distance (c/H0) z (1 + z/2).
"""
import numpy as np
from pe_cosmology import Background, register


def background(ctx):
    return Background(lambda z: 1 + z, omega_k=1.0, h0_km_s_mpc=ctx.parameters["H0_km_s_mpc"])


register(background)
