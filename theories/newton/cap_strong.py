"""Newtonian gravity and absolute time, applied to compact binaries.

binary.post_keplerian   Two point masses attracting by the inverse-square law move on closed, fixed
                        ellipses for ever: no periastron advance (Bertrand), no radiation and so no
                        orbital decay, no precession of a spinning body's axis.  Time is absolute, so a
                        moving clock deep in a potential keeps the same time as one at rest far away
                        (no Einstein delay), and light is not delayed by a mass (no Shapiro delay).
                        shapiro_s is returned as the geometric sine of the inclination from Kepler's
                        third law; with shapiro_r = 0 it multiplies nothing.
gw.propagation.lag,     Declined: the force acts instantaneously and there are no gravitational waves;
gw.polarizations        a distant detector feels only a static-looking tidal field falling as 1/r^5.
gravity.shadow.diameter Declined: classical physics before 1900 has no agreed law for light near a mass.
"""
import math

import numpy as np

from pe.sdk import Declined


def register(T):

    @T.capability("binary.post_keplerian")
    def post_keplerian(ctx, Pb, e, x, mu1, mu2):
        c = ctx.const["c"]
        mu1 = np.asarray(mu1, dtype=float)
        mu2 = np.asarray(mu2, dtype=float)
        zero = np.zeros_like(mu1)
        n = 2.0 * math.pi / Pb
        a = np.cbrt((mu1 + mu2) / (n * n))               # Kepler's third law: relative semi-major axis
        sin_i = c * x / (a * mu2 / (mu1 + mu2))          # projected over true size of body 1's orbit
        return {"omega_dot": zero, "gamma": zero, "pb_dot": zero, "shapiro_r": zero, "shapiro_s": sin_i,
                "delta_theta": zero, "spin_precession_1": zero, "spin_precession_2": zero}

    @T.capability("gw.propagation.lag")
    def gw_lag(ctx, f):
        raise Declined("Newtonian gravity acts instantaneously and has no gravitational waves")

    @T.capability("gw.polarizations")
    def gw_polarizations(ctx):
        raise Declined("Newtonian gravity has no gravitational radiation")

    @T.capability("gravity.shadow.diameter")
    def shadow(ctx, mu):
        raise Declined("no law for the propagation of light near a compact mass")
