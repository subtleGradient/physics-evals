"""Nordstrom's scalar theory (1913) in the form of Einstein and Fokker (1914).

Spacetime is conformally flat, g = phi^2 eta.  In vacuum the field equation
R = 0 reads box(phi) = 0, so outside a static spherical body
phi = 1 - GM/(r c^2) exactly, with GM fixed by the Newtonian limit:

    ds^2 = (1 - GM/(r c^2))^2 (-c^2 dt^2 + dr^2 + r^2 dOmega^2).

Bodies follow timelike geodesics, light null geodesics, clocks read proper
time.  All static observables are computed from this metric by
sdk/python/pe_geodesics.py.
"""
from pe_geodesics import StaticMetric
from pe_gravity import register


def conformally_flat(gm, c):
    m = gm / c ** 2

    def phi2(r):
        return (1 - m / r) ** 2

    return StaticMetric(phi2, phi2, lambda r: r * r * phi2(r), "Nordstrom (conformally flat)")


def frame_dragging(inputs, ctx):
    """g = phi^2 eta for every source, moving or not: there is no g_0i, hence no dragging of frames."""
    return 0.0


register(conformally_flat, frame_dragging=frame_dragging)
