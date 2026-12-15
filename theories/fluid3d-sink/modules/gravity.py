"""Light follows the acoustic metric of the inflow; bodies, clocks and gyroscopes are Newtonian (S1-S4)."""
from pe_geodesics import StaticMetric
from pe_gravity import register
from pe_theory import Abstain, observable


def acoustic_metric(gm, c):
    """Waves of speed c in a radial inflow v(r) = sqrt(2 GM / r), written in the time that makes the metric diagonal."""
    def slowing(r):
        inflow_squared = 2 * gm / r
        return 1 - inflow_squared / c ** 2
    return StaticMetric(slowing, lambda r: 1 / slowing(r), lambda r: r * r, "acoustic metric of the inflow")


register(acoustic_metric, matter=False, light=True, clocks=False, gyros=False)


@observable("orbit.perihelion_advance")
def perihelion_advance(inputs, ctx):
    # S3: the acceleration of a body is exactly -GM/r^2, so bound orbits are closed ellipses.
    return {"advance_arcsec_per_century": 0.0}


@observable("clock.gravitational_redshift")
def gravitational_redshift(inputs, ctx):
    # S1: clocks tick absolute time, and a steady flow leaves the frequency of a wave unchanged.
    return {"fractional_frequency_shift": 0.0}


@observable("gyro.precession")
def gyroscope_precession(inputs, ctx):
    if "frame_dragging_mas_per_yr" in ctx.outputs:
        raise Abstain("the draft has no statement about the inflow of a rotating body")
    # S1: a spin axis keeps its direction in absolute space.
    return {"geodetic_mas_per_yr": 0.0}
