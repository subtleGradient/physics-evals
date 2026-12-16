"""Milne: the redshift is the Doppler shift of a receding source, so intervals are stretched by the same factor.

In the empty Robertson-Walker universe (equivalently, special relativity for a source receding at the speed
that gives redshift z) two signals emitted dt apart in the source's frame arrive (1 + z) dt apart.
Added by context th-outsider on 2026-12-15 for cosmology/supernova-time-dilation.
"""
import numpy as np
from pe_theory import observable


@observable("cosmo.time_dilation")
def time_dilation(inputs, ctx):
    ratio = 1.0 + np.asarray(inputs["z"], dtype=float)
    answer = {"duration_ratio": ratio, "aging_rate": 1.0 / ratio}
    return {name: answer[name] for name in ctx.outputs}


@observable("galaxy.surface_brightness_dimming")
def surface_brightness_dimming(inputs, ctx):
    """Tolman: with conserved photons on null rays of a metric, the luminosity distance is (1 + z)^2 times the
    angular-diameter distance, so the bolometric surface brightness of a given object falls as (1 + z)^-4."""
    return {"sb_dimming_exponent": np.full(len(np.atleast_1d(inputs["z_high"])), 4.0)}
