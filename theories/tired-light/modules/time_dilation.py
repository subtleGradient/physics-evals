"""Tired light: no time dilation (the module docstring of cosmology.py, consequence of P2).

A photon that loses energy on its way through a static Euclidean space arrives later than it left by the
light-travel time d/c, the same for every photon from one source.  Two photons emitted dt apart arrive dt
apart: the observed duration of any event equals its duration at the source, at every redshift.
Added by context th-outsider on 2026-12-15 for cosmology/supernova-time-dilation.
"""
import numpy as np
from pe_theory import observable


@observable("cosmo.time_dilation")
def time_dilation(inputs, ctx):
    one = np.ones_like(np.asarray(inputs["z"], dtype=float))
    return {name: one for name in ctx.outputs}          # duration_ratio and its reciprocal aging_rate alike
