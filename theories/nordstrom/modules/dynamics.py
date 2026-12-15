"""Nordstrom's scalar theory where gravity moves.

Field equation (Einstein-Fokker form): R = 24 pi G T / c^4 with g = phi^2 eta, which is
box(phi) = -(4 pi G / c^4) phi^3 T in flat coordinates; in vacuum box(phi) = 0.
"""
from pe_theory import observable


@observable("gw.speed")
def gw_speed(inputs, ctx):
    """Vacuum: box(phi) = 0 with the flat d'Alembertian.  Light follows the null cones of
    phi^2 eta, which are those of eta.  Scalar waves and light share one cone."""
    return {"c_over_vgw_minus_1": 0.0}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """Static vacuum solution phi = 1 - GM/(r c^2), exactly; a slow test body feels
    -c^2 grad(ln phi) -> -GM/r^2 as c -> infinity.  Nothing is left over."""
    return {"extra_acceleration_m_s2": 0.0}
