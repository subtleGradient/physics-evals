"""Newtonian gravity of a point mass, absolute space and absolute time.

Bodies: the inverse-square law gives closed ellipses.  Clocks and gyroscopes:
absolute time and absolute space give no effect.  Light: Newton's theory does
not say whether light has weight; the answers for light are those of the
corpuscular hypothesis (Cavendish 1784, Soldner 1801), a particle that has
speed c far from the body and falls like any other, and are declared as a
postulate.  No answer is given for the black-hole shadow.
"""
import math

import mpmath as mp
from pe_theory import Abstain, observable

DIGITS = 40


@observable("orbit.perihelion_advance")
def perihelion_advance(inputs, ctx):
    """Bound orbits in an inverse-square field close (Principia, Book I, Props. 11 and 45)."""
    return {"advance_arcsec_per_century": 0.0}


def corpuscle(inputs, ctx):
    return inputs["gm_m3_s2"] / ctx.constants["c"] ** 2


@observable("light.deflection")
def light_deflection(inputs, ctx):
    """Direction of flight of a corpuscle at the observer against its direction far away.

    The orbit is the hyperbola 1/r = (m/b^2)(1 + e cos(theta)) with m = GM/c^2,
    angular momentum b c and e = sqrt(1 + b^2/m^2).  It comes in from the
    asymptote at -theta_inf, cos(theta_inf) = -1/e, and reaches the observer at
    theta_obs.  Energy conservation gives its speed there, c sqrt(1 + 2m/R), so
    seeing it at the angle psi from the body fixes b = R sin(psi) sqrt(1 + 2m/R).
    A straight line would sweep pi - psi; the difference is the shift.
    """
    with mp.workdps(DIGITS):
        m = mp.mpf(corpuscle(inputs, ctx))
        R, psi = mp.mpf(inputs["observer_distance_m"]), mp.radians(mp.mpf(inputs["elongation_deg"]))
        b = R * mp.sin(psi) * mp.sqrt(1 + 2 * m / R)
        e = mp.sqrt(1 + (b / m) ** 2)
        theta_inf = mp.acos(-1 / e)
        theta_obs = mp.acos(min(mp.mpf(1), (b * b / (m * R) - 1) / e))
        swept = theta_inf + (theta_obs if psi < mp.pi / 2 else -theta_obs)
        return {"deflection_arcsec": float(mp.degrees(psi + swept - mp.pi) * 60 * 60)}


def flight_excess(m, R, b):
    """c (time from the point of closest approach out to R) minus sqrt(R^2 - b^2).

    dr/dt = c sqrt(1 + 2m/r - b^2/r^2) integrates to
    sqrt(r^2 + 2 m r - b^2) - m ln[(r + m + sqrt(r^2 + 2 m r - b^2)) / sqrt(m^2 + b^2)].
    """
    root = mp.sqrt(R * R + 2 * m * R - b * b)
    return root - m * mp.log((R + m + root) / mp.sqrt(m * m + b * b)) - mp.sqrt(R * R - b * b)


@observable("light.shapiro_delay")
def shapiro_delay(inputs, ctx):
    """A falling corpuscle speeds up near the body: the signal arrives early."""
    c = ctx.constants["c"]
    with mp.workdps(DIGITS):
        m = mp.mpf(corpuscle(inputs, ctx))
        stations = [mp.mpf(inputs["emitter_distance_m"]), mp.mpf(inputs["reflector_distance_m"])]
        excess = {key: sum(flight_excess(m, R, mp.mpf(inputs[f"impact_parameter_{key}_m"])) for R in stations) for key in ("near", "far")}
        return {"delay_change_us": float(2 * (excess["near"] - excess["far"]) / c * mp.mpf(10) ** 6)}


@observable("clock.gravitational_redshift")
def gravitational_redshift(inputs, ctx):
    """Absolute time: identical clocks keep the same rate wherever they are."""
    return {"fractional_frequency_shift": 0.0}


@observable("gyro.precession")
def gyroscope(inputs, ctx):
    """Absolute space: a gyroscope free of torques keeps its axis relative to the fixed stars."""
    return {name: 0.0 for name in ctx.outputs}


@observable("bh.shadow_diameter")
def shadow(inputs, ctx):
    raise Abstain("a point mass captures no corpuscle; the dark star of Michell and Laplace hides a disc "
                  "the size of the star, which Newtonian gravity does not fix")
