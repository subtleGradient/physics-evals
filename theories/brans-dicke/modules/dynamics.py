"""Brans-Dicke theory where gravity moves.

Field content: metric g and scalar phi, with G_local ~ 1/phi; matter couples to g only.
PPN parameters (Will, arXiv:1403.7377, Table 3): gamma = (1 + omega)/(2 + omega), beta = 1,
xi = alpha_1 = alpha_2 = 0.  Nordtvedt parameter eta = 1/(2 + omega) (Will, p.46).
"""
from pe_theory import Abstain, observable

SENSITIVITIES = ("the answer contains the sensitivities s_A = d ln M_A / d ln phi of the two neutron stars "
                 "(Will 2014, Table 6), which depend on the equation of state and are not computed here")


def omega(ctx):
    return ctx.parameters["omega_bd"]


@observable("gw.speed")
def gw_speed(inputs, ctx):
    """Far from the source the tensor perturbation and the scalar perturbation both obey the wave
    equation of the background metric; the scalar is massless.  Both travel on the light cone."""
    return {"c_over_vgw_minus_1": 0.0}


@observable("gw.potential_delay")
def potential_delay(inputs, ctx):
    """The tensor wave and light both follow null paths of the one metric that matter couples to;
    each is delayed by (1 + gamma) (GM/c^3) ln(D/r) with the same gamma = (1 + omega)/(2 + omega)."""
    return {"gw_minus_light_delay_s": 0.0}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """The scalar is massless: its contribution to the force between two bodies falls as 1/r^2 and is
    part of the measured gravitational constant, G = (4 + 2 omega)/(3 + 2 omega)/phi_0.  No other
    length or acceleration scale exists in the theory."""
    return {"extra_acceleration_m_s2": 0.0}


@observable("binary.orbital_decay")
def orbital_decay(inputs, ctx):
    raise Abstain(SENSITIVITIES)


@observable("binary.post_keplerian")
def post_keplerian(inputs, ctx):
    raise Abstain(SENSITIVITIES)


@observable("freefall.self_gravity")
def self_gravity(inputs, ctx):
    """A body's gravitational binding energy depends on the local G ~ 1/phi, and phi varies in the field
    of the Sun: the body's mass depends on where it is, which is a force.  m_grav/m_inertial =
    1 + eta U/(M c^2) with eta = 1/(2 + omega) (= 4 beta - gamma - 3)."""
    eta = 1.0 / (2.0 + omega(ctx))
    return {"acceleration_difference": (inputs["self_energy_weight_ratio"] - 1.0 + eta) * inputs["self_energy_fraction_difference"]}


@observable("gravity.constant_drift")
def constant_drift(inputs, ctx):
    """Matter-dominated, spatially flat power-law solution of the Brans-Dicke cosmological equations
    (verified symbolically in derivations/bd_cosmology.py; no source on this machine prints it):
        a ~ t^p, phi ~ t^q, p = (2 omega + 2)/(3 omega + 4), q = 2/(3 omega + 4),
    so G-dot/G = -phi-dot/phi = -q/t = -(q/p) H = -H/(1 + omega).  The sensitivity of the Sun and of the
    Earth to phi is 1e-6 and below, so the same rate governs both orbits.  With a cosmological
    constant the present rate is smaller by a factor of a few, depending on how the vacuum energy
    is coupled; it remains of order H0/omega."""
    metres_per_mpc = 1e6 * ctx.constants["pc"]
    hubble_per_yr = inputs["hubble_constant_km_s_mpc"] * 1e3 / metres_per_mpc * ctx.constants["julian_year"]
    return {"gdot_over_g_per_yr": -hubble_per_yr / (1.0 + omega(ctx))}


@observable("gravity.preferred_frame")
def preferred_frame(inputs, ctx):
    """Generally covariant field equations for g and phi, no prior geometry, and the background value
    of a scalar defines no direction: alpha_1 = alpha_2 = 0, xi = 0 (Will, Table 3).  Both fields
    propagate on the cone of the metric; if that cone had the limiting speed r c while matter kept c,
    the boosted static potential would be anisotropic with alpha_2 = 1/r^2 - 1 (see the same observable
    in theories/general-relativity)."""
    ratio = inputs.get("gravity_to_light_speed_ratio", 1.0)
    values = {"alpha_1": 0.0, "alpha_2": 1.0 / ratio ** 2 - 1.0, "xi": 0.0}
    return {name: values[name] for name in ctx.outputs}
