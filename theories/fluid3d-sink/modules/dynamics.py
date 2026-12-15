"""What the draft says about gravity that moves: the speed of its waves and the field of one mass."""
from pe_theory import observable


@observable("gw.speed")
def gw_speed(inputs, ctx):
    # Gravitational disturbances and light are both waves of the one fluid, with the one speed,
    # carried by the same flow: they arrive together at every frequency and over any distance.
    return {"c_over_vgw_minus_1": 0.0}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    # The acceleration of a slow body in the inflow v = sqrt(2GM/r) is (v.grad)v = -GM/r^2 exactly.
    return {"extra_acceleration_m_s2": 0.0}
