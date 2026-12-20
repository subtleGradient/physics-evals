"""Cosmological time dilation in a Robertson-Walker metric.  Additive module (helper pk-decisive, session 3).

Derivation.  ds^2 = -c^2 dt^2 + a(t)^2 dl^2 with dl^2 the metric of a homogeneous space, and light on null
geodesics.  A ray from a comoving source at coordinate distance chi to a comoving observer satisfies

    chi = integral from t_e to t_o of c dt / a(t).

chi is the same for a second signal emitted dt_e later and received dt_o later, so dt_o / a(t_o) = dt_e / a(t_e):

    dt_o = (1 + z) dt_e,     1 + z = a(t_o) / a(t_e).

The same two lines applied to successive wave crests define the redshift, so the stretch of any interval
equals the stretch of the wavelength, whatever a(t) is and whatever the spatial curvature.  No parameter of
the Lambda-CDM fit enters.  (Peculiar velocities and gravitational redshifts multiply both factors alike.)

    aging rate       dt_e / dt_o = 1 / (1 + z)
    stretch exponent b = 1 over any range of redshift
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
