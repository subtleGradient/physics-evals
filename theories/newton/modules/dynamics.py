"""Newtonian gravity where gravity would have to move: it does not.

The force between two bodies depends on where they are now.  Nothing propagates, nothing is
radiated, and there is no frame but absolute space, in which the law holds as written.
"""
import math

from pe_theory import Abstain, observable


@observable("gw.speed")
def gw_speed(inputs, ctx):
    """Action at a distance: a change in the source is felt everywhere at the same absolute time.
    The signal takes no time, so c/v - 1 = -1 exactly (Laplace's bound from the Moon's motion
    was already v > 7e6 c)."""
    return {"c_over_vgw_minus_1": -1.0}


@observable("gw.potential_delay")
def potential_delay(inputs, ctx):
    """The gravitational signal is not delayed by anything: it takes no time.  Light, on the
    corpuscular hypothesis this theory uses elsewhere, moves at c (1 + GM/(r c^2)) in the potential
    and gains (GM/c^3) ln(D/r) on a radial path.  The difference of the two 'delays' is therefore
    +(GM/c^3) ln(D/r): the light is advanced, the gravitational signal is not.  (The time the light
    needs to cover the distance at all is the subject of gw.speed.)"""
    metres = {"kpc": 1e3 * ctx.constants["pc"], "mpc": 1e6 * ctx.constants["pc"]}
    ratio = inputs["distance_mpc"] * metres["mpc"] / (inputs["inner_radius_kpc"] * metres["kpc"])
    return {"gw_minus_light_delay_s": inputs["gm_m3_s2"] / ctx.constants["c"] ** 3 * math.log(ratio)}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """The law is the inverse square and nothing else (Principia III, Props. 1-8)."""
    return {"extra_acceleration_m_s2": 0.0}


@observable("binary.orbital_decay")
def orbital_decay(inputs, ctx):
    """Two point masses under the inverse-square law conserve energy and angular momentum; the
    orbit is a fixed ellipse and its period does not change, whatever the masses are.  (The
    periastron advance among the inputs is itself something this theory cannot produce for point
    masses; the question asked is the decay, and the answer does not depend on it.)"""
    return {"orbital_period_derivative": 0.0}


@observable("binary.post_keplerian")
def post_keplerian(inputs, ctx):
    """Periastron: closed ellipse, no advance.  Clock term: absolute time, no dilation and no redshift.
    Propagation delay: Newton's gravitation says nothing about light; with the corpuscular hypothesis
    this theory uses elsewhere, a corpuscle moves at c (1 + G m / (r c^2)) near the companion and arrives
    early, -(G m_B / c^3) ln(...) where general relativity has +2 (G m_B / c^3) ln(...): a range of
    -G m_B / (2 c^3), with m_B from Kepler's third law (a = c x (1 + R) / sin i, G M = n^2 a^3)."""
    n = 2.0 * math.pi / (inputs["orbital_period_d"] * ctx.constants["day"])
    total_s = n * n * (inputs["projected_semi_major_axis_s"] * (1.0 + inputs["mass_ratio"]) / inputs["shapiro_shape"]) ** 3
    values = {"periastron_advance_deg_per_yr": 0.0, "einstein_delay_s": 0.0,
              "shapiro_range_s": -total_s / (1.0 + inputs["mass_ratio"]) / 2.0}
    return {name: values[name] for name in ctx.outputs}


@observable("freefall.self_gravity")
def self_gravity(inputs, ctx):
    """Mass is quantity of matter, and weight is proportional to it (Principia III, Prop. VI).  The
    work done in assembling a body is not matter and has neither weight nor inertia: two bodies
    fall alike whatever their self-energy.  The handle asks what would follow if self-energy had
    weight out of proportion to its inertia; in this theory it has neither, and the answer does
    not move."""
    return {"acceleration_difference": 0.0}


@observable("gravity.constant_drift")
def constant_drift(inputs, ctx):
    """The law has one constant and no mechanism that could change it."""
    return {"gdot_over_g_per_yr": 0.0}


@observable("gravity.preferred_frame")
def preferred_frame(inputs, ctx):
    """The force depends on the instantaneous separation and on nothing else, and rods and clocks
    are the same in every Galilean frame: the field of a moving body is isotropic in its own
    coordinates at every speed, so the anisotropy that alpha_2 measures is zero.  (The handle does
    not apply: the action is instantaneous whatever light does.)  alpha_1 and xi multiply
    velocity-dependent and second-order potentials that this theory does not contain."""
    if "alpha_2" not in ctx.outputs:
        raise Abstain("alpha_1 and xi are coefficients of post-Newtonian potentials (g_0i, Phi_W); Newtonian gravity has no such terms to put a coefficient on")
    return {"alpha_2": 0.0}
