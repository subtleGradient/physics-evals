"""Where gravity moves, in a theory whose only gravitational field is the scalar K.

What the scalar field equation implies is answered; what would need the two-body problem of the
model, which its sources do not work out, is declined.
"""
from pe_theory import Abstain, observable


@observable("gw.speed")
def gw_speed(inputs, ctx):
    """Small disturbances of K obey the wave equation with the local speed of light c/K; far from
    masses K = 1 and the wave keeps step with light at every frequency (no scale appears)."""
    return {"c_over_vgw_minus_1": 0.0}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """The Newtonian limit of a test particle in K = exp(2GM/rc^2) is -GM/r^2 exactly: the model has
    no other length or acceleration scale."""
    return {"extra_acceleration_m_s2": 0.0}


TWO_BODIES = ("the model's sources give the field of one static mass and the motion of test bodies in it; the field and the "
              "motion of two comparable, strongly self-gravitating bodies, and the energy carried off by waves of K, are not worked out")


@observable("binary.orbital_decay")
def orbital_decay(inputs, ctx):
    raise Abstain(TWO_BODIES)


@observable("binary.post_keplerian")
def post_keplerian(inputs, ctx):
    raise Abstain(TWO_BODIES)
