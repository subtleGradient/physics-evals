"""Tired light: no time dilation.  Additive module (helper pk-decisive, session 3).

From the postulates in modules/cosmology.py.  P1: space is Euclidean and static, so the light-travel time
from a source at rest at distance d is d/c for every signal.  P2: a photon loses energy on the way "and
nothing else happens to it".  Two signals emitted dt apart therefore arrive dt apart, at any redshift:

    aging rate 1,   stretch exponent 0.

This is the consequence Zwicky's hypothesis is known for, and the one Blondin et al. 2008 (arXiv:0804.3595,
Sec. 4, p.7-8) test it by: "this hypothesis does not predict a time-dilation effect".
"""
import numpy as np
from pe_theory import observable


@observable("cosmo.time_dilation")
def time_dilation(inputs, ctx):
    outputs = {}
    if "aging_rate" in ctx.outputs:
        outputs["aging_rate"] = np.ones_like(np.asarray(inputs["z"], dtype=float))
    if "stretch_exponent" in ctx.outputs:
        outputs["stretch_exponent"] = 0.0
    return outputs
