"""Milne's empty universe: time dilation (1 + z).  Additive module (helper pk-decisive, session 3).

Two routes, same answer.  As a Robertson-Walker metric with a(t) proportional to t: the interval between two
signals is stretched by a(t_o)/a(t_e) = 1 + z, as for any a(t).  In Milne's own flat-spacetime picture: a
galaxy recedes at speed v, and a clock on it is seen to tick slow by the relativistic Doppler factor
sqrt((1 + v/c)/(1 - v/c)), which is exactly the factor by which its light is reddened, 1 + z.
"""
import math

import numpy as np
from pe_theory import observable


def observed_duration(z):
    """Observed duration of a process of unit emitted duration at redshift z."""
    return 1.0 + np.asarray(z, dtype=float)


@observable("cosmo.time_dilation")
def time_dilation(inputs, ctx):
    outputs = {}
    if "aging_rate" in ctx.outputs:
        outputs["aging_rate"] = 1.0 / observed_duration(inputs["z"])
    if "stretch_exponent" in ctx.outputs:
        low, high = inputs["z_min"], inputs["z_max"]
        outputs["stretch_exponent"] = (math.log(float(observed_duration(high)) / float(observed_duration(low)))
                                       / math.log((1.0 + high) / (1.0 + low)))
    return outputs
