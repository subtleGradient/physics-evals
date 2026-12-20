"""The field of a body in Einstein-Cartan theory: outside matter it is Einstein's.

The torsion equation is algebraic: torsion is non-zero only where there is spin, and "must vanish in vacuum"
(Mao, Tegmark, Guth and Cabi, arXiv:gr-qc/0608121v4, p.2).  Outside a body the field equations are then
Einstein's vacuum equations, whose static, spherically symmetric solution is Schwarzschild's and, to first
order in the body's spin, Kerr's.  Test bodies and light follow its geodesics, and a gyroscope is transported
in parallel (with no torsion in vacuum the two connections coincide).

The perihelion, the bending and delay of light, the redshift of clocks, the shadow of a hole and the
geodetic precession are computed below from that metric by the shared geodesic code
(sdk/python/pe_gravity.py); frame dragging from the first-order Kerr term, G J / (2 c^2 r^3) averaged over a
polar orbit, times cos(declination) for an axis in the orbital plane.  Nothing is taken from another row.
"""
import math

from pe_geodesics import StaticMetric
from pe_gravity import ARCSEC, JULIAN_YEAR_S, register


def metric(gm, c):
    rs = 2 * gm / c ** 2
    return StaticMetric(lambda r: 1 - rs / r, lambda r: 1 / (1 - rs / r), lambda r: r * r, "Einstein-Cartan vacuum")


def frame_dragging(inputs, ctx):
    c = ctx.constants["c"]
    rate = inputs["gm_m3_s2"] * inputs["spin_angular_momentum_per_mass_m2_s"] / (2 * c ** 2 * inputs["orbit_radius_m"] ** 3)
    return rate * math.cos(math.radians(inputs["gyro_declination_deg"])) / ARCSEC * 1e3 * JULIAN_YEAR_S


register(metric, frame_dragging=frame_dragging)
