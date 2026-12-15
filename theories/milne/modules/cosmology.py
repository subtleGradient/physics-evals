"""Milne: empty, open, coasting.  E(z) = 1 + z with Omega_k = 1, no shape parameter.

Transverse distance (c/H0) sinh(ln(1 + z)), luminosity distance (c/H0) z (1 + z/2).
The model contains no matter and no radiation, so it has no sound horizon: the
questions about the CMB acoustic scale and the absolute BAO ruler are left unanswered.
"""
import numpy as np
from pe_cosmology import Background, register
from pe_theory import observable


def background(ctx):
    return Background(lambda z: 1 + z, omega_k=1.0, h0_km_s_mpc=ctx.parameters["H0_km_s_mpc"],
                      c_km_s=ctx.constants["c"] / 1000)


register(background)


@observable("cosmo.cmb_temperature")
def cmb_temperature(inputs, ctx):
    """A black body seen from a frame receding with redshift z is a black body cooler by (1 + z), so the
    background at redshift z has T(z) = T0 (1 + z), as in any expanding model.  The empty model does not say
    where the radiation comes from."""
    return {"T_K": ctx.constants["T_cmb"] * (1 + np.asarray(inputs["z"], dtype=float))}
