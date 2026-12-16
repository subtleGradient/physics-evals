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
