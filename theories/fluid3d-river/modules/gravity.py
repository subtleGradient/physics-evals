"""The acoustic metric of the inflow, for everything that moves (R1, R2)."""
from pe_geodesics import StaticMetric
from pe_gravity import register


def acoustic_metric(gm, c):
    """Waves of speed c in a radial inflow v(r) = sqrt(2 GM / r), written in the time that makes the metric diagonal."""
    def slowing(r):
        inflow_squared = 2 * gm / r
        return 1 - inflow_squared / c ** 2
    return StaticMetric(slowing, lambda r: 1 / slowing(r), lambda r: r * r, "acoustic metric of the inflow")


register(acoustic_metric)
