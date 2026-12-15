"""General relativity outside one body.

Static field: the Schwarzschild geometry.  Perihelion advance, light deflection,
Shapiro delay, redshift, geodetic precession and the shadow are computed from
the metric by sdk/python/pe_geodesics.py (exact geodesics, no post-Newtonian
expansion); this module supplies the metric and nothing else.

Rotation: the gravitomagnetic field of a slowly rotating body to first order in
its angular momentum (Lense and Thirring 1918; Schiff 1960).
"""
import math

from pe_geodesics import StaticMetric
from pe_gravity import ARCSEC, JULIAN_YEAR_S, register


def schwarzschild(gm, c):
    rs = 2 * gm / c ** 2
    return StaticMetric(lambda r: 1 - rs / r, lambda r: 1 / (1 - rs / r), lambda r: r * r, "Schwarzschild")


def frame_dragging(inputs, ctx):
    """Drift of a gyroscope on a circular polar orbit, mas per year.

    Omega = (G/c^2 r^3) [3 (J.n) n - J]; averaged over a polar orbit this is
    G J / (2 c^2 r^3) along the spin of the body, and a gyroscope whose axis
    lies in the orbital plane at declination delta turns at that rate times
    cos(delta), out of the plane.  With J = M j the prefactor is GM j.
    The next order is smaller by GM/(c^2 r), under 1e-9 for the Earth.
    """
    c = ctx.constants["c"]
    rate = inputs["gm_m3_s2"] * inputs["spin_angular_momentum_per_mass_m2_s"] / (2 * c ** 2 * inputs["orbit_radius_m"] ** 3)
    return rate * math.cos(math.radians(inputs["gyro_declination_deg"])) / ARCSEC * 1e3 * JULIAN_YEAR_S


register(schwarzschild, frame_dragging=frame_dragging)
