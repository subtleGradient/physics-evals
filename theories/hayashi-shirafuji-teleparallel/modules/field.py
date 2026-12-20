"""The field of a body in the Hayashi-Shirafuji theory, after Mao, Tegmark, Guth and Cabi (2007).

Metric.  The static, spherically symmetric solution of the Einstein-Hayashi-Shirafuji Lagrangian (their
Sec. VIII, Eq. 106) has a parameter tau that measures its departure from Schwarzschild's; at tau = 0 the
metric of a body is Schwarzschild's, and to first order in the spin Kerr's (p.19).  Test bodies and light
follow the extremals of that metric (their "extremal scheme", Table VI p.21).  The perihelion, the bending
and delay of light, the redshift of clocks and the shadow of a hole are then computed below from this
metric by the shared geodesic code (sdk/python/pe_gravity.py), not taken from another row.  Only tau = 0
is coded: the paper's Fig. 6 case.

Gyroscope.  In the Einstein-Hayashi-Shirafuji family the connection is (their Eq. 115)

    Gamma = (1 - sigma) {Christoffel} + sigma (Weitzenbock),

sigma = 0 being general relativity and sigma = 1 the Hayashi-Shirafuji theory, where curvature vanishes
and torsion carries gravity.  With the spin transported by the full connection, the precession averaged
over a circular polar orbit is the metric's own transport rate times a bias factor (Table VI, p.21;
Eqs. 120-121, p.22):

    geodetic:        b_t  = 1 - sigma - (4/3) tau
    frame dragging:  b_mu = (-G/2) (1 - sigma),      G = -2 (Kerr metric, Table IV)

For sigma = 1 both factors vanish: the torsion's contribution to the transport of the spin cancels the
metric's, and the gyroscope does not precess.  The metric's rates are computed here: the geodetic one by
parallel transport in the metric above, the frame-dragging one from the first-order Kerr term,
G J / (2 c^2 r^3) averaged over a polar orbit, times cos(declination) for an axis in the orbital plane.

In the paper's other scheme (bodies on autoparallels of the full connection) the sigma = 1 theory has no
Newtonian limit: "the autoparallel scheme fails totally" (p.10, below Eq. 38).  Not used.
"""
import math

from pe_geodesics import StaticMetric
from pe_gravity import ARCSEC, JULIAN_YEAR_S, geodetic_mas_per_yr, register
from pe_theory import observable


def metric(gm, c):
    rs = 2 * gm / c ** 2
    return StaticMetric(lambda r: 1 - rs / r, lambda r: 1 / (1 - rs / r), lambda r: r * r, "Hayashi-Shirafuji, tau = 0")


def kerr_frame_dragging(inputs, c):
    """The metric's own frame-dragging rate on a polar orbit, mas per year (first order in the spin)."""
    rate = inputs["gm_m3_s2"] * inputs["spin_angular_momentum_per_mass_m2_s"] / (2 * c ** 2 * inputs["orbit_radius_m"] ** 3)
    return rate * math.cos(math.radians(inputs["gyro_declination_deg"])) / ARCSEC * 1e3 * JULIAN_YEAR_S


register(metric, gyros=False)


@observable("gyro.precession")
def precession(inputs, ctx):
    sigma, tau, c = ctx.parameters["sigma_torsion"], ctx.parameters["tau_metric"], ctx.constants["c"]
    kerr_g = -2
    if "frame_dragging_mas_per_yr" in ctx.outputs:
        bias = (-kerr_g / 2) * (1 - sigma)
        return {"frame_dragging_mas_per_yr": bias * kerr_frame_dragging(inputs, c)}
    bias = 1 - sigma - 4 * tau / 3
    return {"geodetic_mas_per_yr": bias * geodetic_mas_per_yr(metric, inputs, c)}
