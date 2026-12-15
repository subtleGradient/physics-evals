"""General relativity and special relativity in the weak field of the solar system.

What is implemented, and how accurately:

  gravity.static_metric   Schwarzschild in isotropic coordinates, exact (as deviations, no cancellation)
  gravity.ppn             gamma = beta = 1, alpha1 = alpha2 = alpha3 = xi = 0, exact
  periapsis advance       test body on a Schwarzschild geodesic, first post-Newtonian order;
                          neglected: relative corrections of order mu/(c^2 a), 3e-8 for Mercury
  light deflection        first order in mu/(c^2 b); neglected: relative 2e-6 at the solar limb
  light time delay        first post-Newtonian (Shapiro) term for a straight path; neglected:
                          second order and the motion of the Sun, below 1e-6 of the term
  clock redshift          static clocks in Schwarzschild (areal radii), exact
  geodetic precession     gyroscope on a circular Schwarzschild geodesic (areal radius), exact;
                          the oblateness of the central body is not included (evals correct for it)
  frame dragging          Schiff's formula for a slowly rotating body averaged over a circular polar
                          orbit, lowest order; higher multipoles of the body not included
  free fall               Einstein and strong equivalence principles: no dependence on composition
                          or on gravitational self-energy, exact statements of the theory
  light-speed isotropy, time dilation, vacuum dispersion
                          special relativity, exact: no preferred frame, dtau = dt sqrt(1 - v^2/c^2),
                          no dispersion of light in vacuum
"""
import math

import numpy as np


def register(T):

    @T.capability("gravity.static_metric")
    def static_metric(ctx, mu, r):
        # Schwarzschild in isotropic coordinates, x = mu/(r c^2):
        #   -g_tt = ((1 - x/2)/(1 + x/2))^2,   g_rr = g_thth/r^2 = (1 + x/2)^4.
        c = ctx.const["c"]
        x = mu / (np.asarray(r, dtype=float) * c * c)
        conformal = np.expm1(4.0 * np.log1p(x / 2.0))
        return {"dA": -2.0 * x / (1.0 + x / 2.0) ** 2, "dB": conformal, "dC": conformal}

    @T.capability("gravity.ppn")
    def ppn(ctx):
        return {"gamma": 1.0, "beta": 1.0, "alpha1": 0.0, "alpha2": 0.0, "alpha3": 0.0, "xi": 0.0}

    @T.capability("gravity.orbit.periapsis_advance")
    def periapsis_advance(ctx, mu, a, e):
        # Schwarzschild geodesic, first post-Newtonian order: 6 pi mu / (c^2 a (1 - e^2)).
        c = ctx.const["c"]
        return {"advance_per_orbit": 6.0 * math.pi * mu / (c * c * a * (1.0 - e * e))}

    @T.capability("gravity.light.deflection")
    def light_deflection(ctx, mu, b):
        c = ctx.const["c"]
        return {"angle": 4.0 * mu / (c * c * np.asarray(b, dtype=float))}

    @T.capability("gravity.light.time_delay")
    def light_time_delay(ctx, mu, r_emit, r_recv, b):
        # Shapiro: (2 mu/c^3) ln[(r_e + r_r + D)/(r_e + r_r - D)], D = emitter-receiver distance.
        c = ctx.const["c"]
        b = np.asarray(b, dtype=float)
        le, lr = np.sqrt(r_emit ** 2 - b ** 2), np.sqrt(r_recv ** 2 - b ** 2)
        near = b ** 2 / (r_emit + le) + b ** 2 / (r_recv + lr)       # r_e + r_r - D, no cancellation
        return {"delay": 2.0 * mu / c ** 3 * np.log((r_emit + r_recv + le + lr) / near)}

    @T.capability("gravity.clock.redshift")
    def clock_redshift(ctx, mu, r1, r2):
        # Static clocks: dtau/dt = sqrt(1 - 2 mu/(r c^2)).  Ratio minus one, without cancellation.
        c = ctx.const["c"]
        x1 = 2.0 * mu / (np.asarray(r1, dtype=float) * c * c)
        x2 = 2.0 * mu / (np.asarray(r2, dtype=float) * c * c)
        return {"rate_difference": np.expm1(0.5 * (np.log1p(-x2) - np.log1p(-x1)))}

    @T.capability("gravity.free_fall.composition")
    def free_fall_composition(ctx, Z1, N1, m1, Z2, N2, m2):
        return {"eotvos": np.zeros(np.shape(Z1))}

    @T.capability("gravity.free_fall.self_gravity")
    def free_fall_self_gravity(ctx, s1, s2):
        return {"eotvos": np.zeros(np.shape(s1))}

    @T.capability("gravity.gyroscope.geodetic_precession")
    def geodetic_precession(ctx, mu, r):
        # Circular geodesic of areal radius r: the axis turns by 2 pi (1 - sqrt(1 - 3 mu/(r c^2))) per orbit.
        c = ctx.const["c"]
        return {"rate": math.sqrt(mu / r ** 3) * -math.expm1(0.5 * math.log1p(-3.0 * mu / (r * c * c)))}

    @T.capability("gravity.gyroscope.frame_dragging")
    def frame_dragging(ctx, mu, j, r):
        # Schiff: Omega = (G/(c^2 r^3)) (3 (J.n) n - J); its average over a polar orbit is G J/(2 c^2 r^3).
        c = ctx.const["c"]
        return {"rate": mu * j / (2.0 * c * c * r ** 3)}

    @T.capability("relativity.light_speed_anisotropy")
    def light_speed_anisotropy(ctx, v):
        return {"anisotropy": np.zeros(np.shape(v))}

    @T.capability("relativity.time_dilation")
    def time_dilation(ctx, v):
        c = ctx.const["c"]
        beta = np.asarray(v, dtype=float) / c
        return {"deficit": -np.expm1(0.5 * np.log1p(-beta * beta))}

    @T.capability("relativity.vacuum_dispersion")
    def vacuum_dispersion(ctx, E):
        return {"delay_per_length": np.zeros(np.shape(E))}
