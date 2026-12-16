"""Gravity that moves, in the fork.

Kept from the manuscripts: one wave operator and one speed c for the symmetric (gravitational) and the
antisymmetric (electromagnetic) part of the tensor,
https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L839-L844

Departure F2, restated in this session as four properties of the medium (README.md, "F2 as four properties").
The manuscripts give the field of one static body and, in weak fields, the Kroener incompatibility of the strain,
which is the linearized Einstein tensor (P Sec. 4.3); they give no equation for a strong field that changes.  The fork
postulates that the response of the symmetric part (L1) is sourced by the stress of defects and waves, (L2) contains
the symmetric part and nothing else of the medium (not its rest frame u_mu,
https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L172,
and not a separate scalar), (L3) is of second order, (L4) conserves stress.  By Lovelock's theorem (1971) such
equations are Einstein's, and the author's printed static line element is already their solution outside one body.
Everything that follows is general relativity's number.

What this module computes itself, in a line or two each, because it is a direct reading of a postulate: the speed
and the path of gravitational waves (K1), the constancy of G, the absence of preferred-frame and Nordtvedt effects
(L2).  What it still BORROWS from theories/status-quo, because the calculation is Einstein's and long: the orbital
decay of binary pulsars (the quadrupole formula) and the post-Keplerian parameters (the two-body problem at first
post-Newtonian order).  The fork's one statement of its own here is the excess of the yield law F1.
"""
from pe_theory import borrow, observable

import medium

borrow("status-quo", "modules/dynamics.py", only=["binary.orbital_decay", "binary.post_keplerian"])


@observable("gw.speed")
def gw_speed(inputs, ctx):
    """Kept: "longitudinal volumetric strain (gravity) and transverse rotational strain (electromagnetism)
    are forced to propagate at the identical acoustic phase limit of the continuum (c)", P#L839-L844.
    Under F2 the radiating modes are the two transverse ones; their speed is the same c."""
    return {"c_over_vgw_minus_1": 0.0}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """F1 in the solar system: g - g_N = g_N / (exp(sqrt(g_N / a0)) - 1), which is below 1e-300 m/s^2 for
    every planet.  (The original answered zero because its switch is abrupt.)  Unlike the status quo the
    fork has no cosmological-constant term here: its expansion law (K5) is not Lambda-CDM's."""
    newtonian = inputs["gm_m3_s2"] / inputs["orbit_radius_m"] ** 2
    return {"extra_acceleration_m_s2": float(medium.excess(newtonian, medium.yield_acceleration(ctx)))}


@observable("gw.potential_delay")
def potential_delay(inputs, ctx):
    """K1: the symmetric and the antisymmetric part obey one wave operator.  In the admittance of K2 a wave of either
    part has the radial speed c alpha_s^2 (the index 1 / alpha_s^2 of modules/gravity.py), so both are held back by the
    same time on the same path, whatever the potential."""
    return {"gw_minus_light_delay_s": 0.0}


@observable("gravity.constant_drift")
def constant_drift(inputs, ctx):
    """G is a constant of the medium.  The manuscripts let a0, not G, depend on the epoch
    (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1670-L1677)."""
    return {"gdot_over_g_per_yr": 0.0}


@observable("freefall.self_gravity")
def self_gravity(inputs, ctx):
    """L2: no scalar and no rest frame enter the response of the symmetric part, so gravitational binding energy
    falls like every other energy (the fork's own Nordtvedt parameter is zero).  The eval's handle is an extra weight
    of self-energy, over and above the theory's: the answer is (handle - 1) times the difference in self-energy."""
    return {"acceleration_difference": (inputs["self_energy_weight_ratio"] - 1.0) * inputs["self_energy_fraction_difference"]}


@observable("gravity.preferred_frame")
def preferred_frame(inputs, ctx):
    """L2: the rest frame of the continuum does not enter, so alpha_1 = alpha_2 = xi = 0.  The eval's handle is a
    limiting speed r c of the gravitational field different from light's.  K1 says r = 1.  For another r the field of
    a moving body would be its static field boosted with r c while rods and clocks are boosted with c (medium.admittance
    for each): weaker along the motion by (b^2 / 2)(1 - 1 / r^2), which is alpha_2 = 1 / r^2 - 1."""
    ratio = inputs.get("gravity_to_light_speed_ratio", 1.0)
    values = {"alpha_1": 0.0, "alpha_2": 1.0 / ratio ** 2 - 1.0, "xi": 0.0}
    return {name: values[name] for name in ctx.outputs}
