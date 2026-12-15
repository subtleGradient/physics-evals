"""Milne: empty, open, coasting.  E(z) = 1 + z with Omega_k = 1, no shape parameter.

Transverse distance (c/H0) sinh(ln(1 + z)), luminosity distance (c/H0) z (1 + z/2).
The model contains no matter and no radiation, so it has no sound horizon: the
questions about the CMB acoustic scale and the absolute BAO ruler are left unanswered.
"""
from pe_cosmology import Background, register


def background(ctx):
    return Background(lambda z: 1 + z, omega_k=1.0, h0_km_s_mpc=ctx.parameters["H0_km_s_mpc"],
                      c_km_s=ctx.constants["c"] / 1000)


register(background)
