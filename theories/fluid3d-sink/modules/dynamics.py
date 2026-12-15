"""What the draft says about gravity that moves: the speed of its waves, the field of one mass,
falling bodies, the constancy of G, and whether motion through the fluid shows in gravity."""
from pe_theory import Abstain, observable


@observable("gw.speed")
def gw_speed(inputs, ctx):
    # Gravitational disturbances and light are both waves of the one fluid, with the one speed,
    # carried by the same flow: they arrive together at every frequency and over any distance.
    return {"c_over_vgw_minus_1": 0.0}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    # The acceleration of a slow body in the inflow v = sqrt(2GM/r) is (v.grad)v = -GM/r^2 exactly.
    return {"extra_acceleration_m_s2": 0.0}


@observable("freefall.self_gravity")
def self_gravity(inputs, ctx):
    # Everything is moved by the flow alike, gravitational self-energy included.  The draft has no
    # room for a body whose self-energy falls differently, so the handle enters only as defined.
    return {"acceleration_difference": (inputs["self_energy_weight_ratio"] - 1.0) * inputs["self_energy_fraction_difference"]}


@observable("gravity.constant_drift")
def constant_drift(inputs, ctx):
    # The strength of a sink is a constant of the draft.
    return {"gdot_over_g_per_yr": 0.0}


@observable("gravity.preferred_frame")
def preferred_frame(inputs, ctx):
    if "alpha_2" not in ctx.outputs:
        raise Abstain("the draft has no equation for a moving or a rotating source beyond the shape of its potential")
    # The field of a sink moving at w through the fluid is the retarded potential in the fluid's frame,
    # 1/sqrt(x^2 + (1 - w^2/s^2)(y^2 + z^2)) with s the speed of the disturbances.  Rods are rigid (S1),
    # so that anisotropy is what is measured: weaker along the motion by w^2/(2 s^2), which is alpha_2 = 1/r^2
    # with r = s/c, and 1 in the real world.  Nothing contracts to hide it.
    return {"alpha_2": 1.0 / inputs["gravity_to_light_speed_ratio"] ** 2}
