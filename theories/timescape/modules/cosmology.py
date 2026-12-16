"""Timescape cosmology (Wiltshire 2007): the tracker solution, as printed in Dam, Heinesen and Wiltshire 2017.

Source on this machine: arXiv:1706.07236, Appendix A, Eqs. (A3)-(A11) (p.13).  General relativity with
ordinary matter and no dark energy; the universe is a statistical mix of flat "walls" (where observers
and their clocks are) and negatively curved voids, averaged with Buchert's equations.  Clocks in walls
run slow relative to the volume average by the lapse gamma-bar = (2 + f_v)/2, f_v being the fraction of
the volume in voids.  What a wall observer infers ("dressed" quantities) then shows apparent acceleration.

With t the volume-average time in units of 1/Hbar0 (Hbar0 the "bare" Hubble constant), f = f_v0 the void
fraction today, and b = 2 (1 - f)(2 + f) / (9 f):

    f_v(t)   = t / (t + 3 b / 2)                                                    (A7)
    1 + z    = 2^(4/3) t^(1/3) (t + b) / [ f^(1/3) t (2 t + 3 b)^(4/3) ]            (A6)
    d_A      = c t^(2/3) [F(t0) - F(t)],      t0 = (2 + f)/3                        (A4)
    F(t)     = 2 t^(1/3) + (b^(1/3)/6) ln[(t^(1/3) + b^(1/3))^2 / (t^(2/3) - b^(1/3) t^(1/3) + b^(2/3))]
               + (b^(1/3)/sqrt 3) arctan[(2 t^(1/3) - b^(1/3)) / (sqrt 3 b^(1/3))]   (A5)
    d_L      = (1 + z)^2 d_A                                                        (A3)
    Hbar     = (2 + f_v) / (3 t),     H = (4 f_v^2 + f_v + 4) Hbar / [2 (2 + f_v)]  (text after A11)

H is the dressed Hubble parameter, (1/a) da/dtau for the wall clock tau and the dressed scale factor
a = abar / gamma-bar.  Because 1 + z = a0 / a, H is also -(1 + z)^-1 dz/dtau, which is what the ageing
of galaxies measures: that one line is our derivation, the rest is as printed.

The printed formulas neglect radiation ("to an accuracy of 0.3% at late epochs", p.13).  The sound
horizon needs the radiation era and a recalibrated baryon-to-photon ratio (Wiltshire 2007, Sect. 7.2;
Duley, Nazer and Wiltshire 2013, not on this machine), so the two questions that need it are declined.

Distances are returned in units of c/H0, H0 the dressed Hubble constant: Hbar0 = 2 (2 + f) H0 / (4 f^2 + f + 4).
"""
import math

import numpy as np
from pe_cosmology import Distances, register
from pe_theory import Abstain, observable


class Tracker:
    def __init__(self, void_fraction):
        f = float(void_fraction)
        if not 0.0 < f < 1.0:
            raise ValueError("the present void fraction must lie strictly between 0 and 1")
        self.f = f
        self.b = 2 * (1 - f) * (2 + f) / (9 * f)
        self.t0 = (2 + f) / 3
        self.dressed_over_bare = (4 * f * f + f + 4) / (2 * (2 + f))      # H0 / Hbar0

    def redshift(self, t):
        b, f = self.b, self.f
        return 2 ** (4 / 3) * np.cbrt(t) * (t + b) / (np.cbrt(f) * t * (2 * t + 3 * b) ** (4 / 3)) - 1

    def time(self, z):
        """Volume-average time at redshift z, by bisection in ln t (1 + z falls monotonically with t)."""
        z = np.asarray(z, dtype=float)
        low, high = np.full(z.shape, -80.0), np.full(z.shape, math.log(self.t0))
        for _ in range(70):
            middle = 0.5 * (low + high)
            earlier = self.redshift(np.exp(middle)) > z
            low, high = np.where(earlier, middle, low), np.where(earlier, high, middle)
        return np.exp(0.5 * (low + high))

    def void_fraction(self, t):
        return t / (t + 1.5 * self.b)

    def primitive(self, t):
        u, beta = np.cbrt(t), self.b ** (1 / 3)
        return (2 * u + beta / 6 * np.log((u + beta) ** 2 / (u * u - beta * u + beta * beta))
                + beta / math.sqrt(3) * np.arctan((2 * u - beta) / (math.sqrt(3) * beta)))

    def angular_distance(self, z):
        """d_A in units of c/H0 (dressed)."""
        t = self.time(z)
        return self.dressed_over_bare * np.cbrt(t) ** 2 * (self.primitive(self.t0) - self.primitive(t))

    def hubble(self, z):
        """Dressed H(z) / H0."""
        t = self.time(z)
        fv = self.void_fraction(t)
        return (4 * fv * fv + fv + 4) / (6 * t) / self.dressed_over_bare


def laws(ctx):
    tracker = Tracker(ctx.parameters["f_v0"])
    h0 = ctx.parameters["H0_km_s_mpc"]
    return Distances(dm=lambda z: (1 + z) * tracker.angular_distance(z), dh=lambda z: 1 / tracker.hubble(z),
                     e=tracker.hubble, h0_km_s_mpc=h0, unit_mpc=ctx.constants["c"] / 1000 / h0)


register(laws)


@observable("cosmo.cmb_temperature")
def cmb_temperature(inputs, ctx):
    """Photons are conserved and the volume-average temperature falls as 1/abar; a wall clock runs slow by
    gamma-bar, so a wall observer at any epoch measures gamma-bar times the volume-average temperature.
    With 1 + z = abar0 gamma-bar / (abar gamma-bar0) that is T0 (1 + z) for absorbers in walls.  No parameter."""
    return {"T_K": ctx.constants["T_cmb"] * (1 + np.asarray(inputs["z"], dtype=float))}


NO_EARLY = ("the printed tracker solution has no radiation; the sound horizon needs the radiation-era solution and a "
            "recalibrated baryon-to-photon ratio (Wiltshire 2007, Sect. 7.2; Duley et al. 2013, not on this machine), and "
            "the source claims the acoustic angle only 'at the level of a few percent'")


@observable("cosmo.cmb_acoustic_scale")
def cmb_acoustic_scale(inputs, ctx):
    raise Abstain("out of scope: " + NO_EARLY)


@observable("cosmo.bao_absolute")
def bao_absolute(inputs, ctx):
    raise Abstain("out of scope: " + NO_EARLY)


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    raise Abstain("out of scope: the sources on this machine state no primordial spectrum of their own")
