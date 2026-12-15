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


@observable("gw.potential_delay")
def potential_delay(inputs, ctx):
    """Where K is not 1, light travels at c/K and so do small disturbances of K (the same local speed
    enters both wave equations): a potential delays the two alike."""
    return {"gw_minus_light_delay_s": 0.0}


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


@observable("freefall.self_gravity")
def self_gravity(inputs, ctx):
    raise Abstain("whether gravitational self-energy falls like other energy needs the model's field of a self-gravitating, moving body "
                  "(all ten post-Newtonian coefficients, not only gamma = beta = 1 of the static field); the sources do not give it")


@observable("gravity.constant_drift")
def constant_drift(inputs, ctx):
    raise Abstain("the index of the vacuum far from masses is set to 1 by hand; whether the cosmic value of K, and with it the locally "
                  "measured G, drifts is a cosmological question the model's sources do not answer")


@observable("gravity.preferred_frame")
def preferred_frame(inputs, ctx):
    raise Abstain("the metric -(1/K) c^2 dt^2 + K dx^2 is built from the scalar K and the time direction of the frame in which the vacuum "
                  "is at rest, K eta + (K - 1/K) u u; the sources treat only masses at rest in that frame, so the field of a moving "
                  "mass, and with it alpha_1, alpha_2 and xi, is not determined")
