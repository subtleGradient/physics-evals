"""Classical physics before 1900, applied to the solar-system and relativity tests.

Which classical picture is used where (stated because 'classical' is not unique):

  orbits              inverse-square force: bound orbits close (Bertrand), no periapsis advance
  light and gravity   Newton's corpuscles: light is matter moving at c far from masses and falls
                      like any other body (Soldner 1801).  Gives half the observed deflection,
                      and a light-time ADVANCE past a mass (the corpuscle speeds up).
  clocks              absolute time: all clocks tick alike, at any height and any speed
  free fall           gravitational mass is inertial mass (Newton's pendulum experiments,
                      Principia Book III Prop. 6), whatever a body is made of, self-gravity included
  gyroscopes          absolute space: a free gyroscope keeps its direction
  light in vacuum     (no gravity) the wave theory of 1900: light moves at c relative to an ether at
                      rest in the frame of the cosmic background; Galilean addition of velocities;
                      rigid rods; no dispersion in vacuum
"""
import math

import numpy as np


def register(T):

    @T.capability("gravity.orbit.periapsis_advance")
    def periapsis_advance(ctx, mu, a, e):
        # Bertrand's theorem: bound orbits in a 1/r potential close.
        return {"advance_per_orbit": 0.0}

    @T.capability("gravity.light.deflection")
    def light_deflection(ctx, mu, b):
        # Hyperbolic Kepler orbit with speed c at infinity: deflection 2 atan(mu/(b c^2)).
        c = ctx.const["c"]
        return {"angle": 2.0 * np.arctan(mu / (np.asarray(b, dtype=float) * c * c))}

    @T.capability("gravity.light.time_delay")
    def light_time_delay(ctx, mu, r_emit, r_recv, b):
        # Energy conservation for the corpuscle: v^2 = c^2 + 2 mu/r, so 1/v - 1/c = -mu/(r c^3)
        # to first order; integrated along the straight path.
        c = ctx.const["c"]
        b = np.asarray(b, dtype=float)
        le, lr = np.sqrt(r_emit ** 2 - b ** 2), np.sqrt(r_recv ** 2 - b ** 2)
        near = b ** 2 / (r_emit + le) + b ** 2 / (r_recv + lr)
        return {"delay": -mu / c ** 3 * np.log((r_emit + r_recv + le + lr) / near)}

    @T.capability("gravity.clock.redshift")
    def clock_redshift(ctx, mu, r1, r2):
        return {"rate_difference": np.zeros(np.shape(r1))}

    @T.capability("gravity.free_fall.composition")
    def free_fall_composition(ctx, Z1, N1, m1, Z2, N2, m2):
        return {"eotvos": np.zeros(np.shape(Z1))}

    @T.capability("gravity.free_fall.self_gravity")
    def free_fall_self_gravity(ctx, s1, s2):
        return {"eotvos": np.zeros(np.shape(s1))}

    @T.capability("gravity.gyroscope.geodetic_precession")
    def geodetic_precession(ctx, mu, r):
        return {"rate": 0.0}

    @T.capability("gravity.gyroscope.frame_dragging")
    def frame_dragging(ctx, mu, j, r):
        return {"rate": 0.0}

    @T.capability("relativity.light_speed_anisotropy")
    def light_speed_anisotropy(ctx, v):
        # Round trip along the ether wind: c (1 - b^2); across it: c sqrt(1 - b^2); b = v/c.
        c = ctx.const["c"]
        b2 = (np.asarray(v, dtype=float) / c) ** 2
        return {"anisotropy": -b2 - np.expm1(0.5 * np.log1p(-b2))}

    @T.capability("relativity.time_dilation")
    def time_dilation(ctx, v):
        return {"deficit": np.zeros(np.shape(v))}

    @T.capability("relativity.vacuum_dispersion")
    def vacuum_dispersion(ctx, E):
        return {"delay_per_length": np.zeros(np.shape(E))}
