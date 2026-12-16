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


@observable("galaxy.surface_brightness_dimming")
def surface_brightness_dimming(inputs, ctx):
    """Static Euclidean space with an energy-loss redshift: only the energy of each photon changes, so the
    bolometric surface brightness of a given object falls as (1 + z)^-1."""
    return {"sb_dimming_exponent": np.full(len(np.atleast_1d(inputs["z_high"])), 1.0)}
