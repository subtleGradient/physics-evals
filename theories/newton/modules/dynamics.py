"""Newtonian gravity where gravity would have to move: it does not.

The force between two bodies depends on where they are now.  Nothing propagates, nothing is
radiated, and there is no frame but absolute space, in which the law holds as written.
"""
from pe_theory import observable


@observable("gw.speed")
def gw_speed(inputs, ctx):
    """Action at a distance: a change in the source is felt everywhere at the same absolute time.
    The signal takes no time, so c/v - 1 = -1 exactly (Laplace's bound from the Moon's motion
    was already v > 7e6 c)."""
    return {"c_over_vgw_minus_1": -1.0}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """The law is the inverse square and nothing else (Principia III, Props. 1-8)."""
    return {"extra_acceleration_m_s2": 0.0}
