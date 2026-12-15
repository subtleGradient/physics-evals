"""Einstein-aether theory: general relativity plus a dynamical unit timelike vector field u (the aether).

Action (Jacobson, arXiv:0801.1547, Eq. 1.1; Oost, Mukohyama & Wang, arXiv:1802.04303, Eqs. 2.3-2.5):

    S = (1 / 16 pi G) Int sqrt(-g) [ R - M^{ab}_{mn} (D_a u^m)(D_b u^n) + lambda (u.u + 1) ] + S_matter[g],
    M^{ab}_{mn} = c1 g^{ab} g_{mn} + c2 d^a_m d^b_n + c3 d^a_n d^b_m - c4 u^a u^b g_{mn}.

Matter couples to the metric only.  Four dimensionless couplings c1..c4; general relativity is the
limit in which all four vanish.  Everything below is a formula from one of the two papers or from
Will's review (arXiv:1403.7377), evaluated at the couplings declared in theory.yaml; where the papers
say that a function of the couplings exists and do not print it, the general-relativistic value is
returned with an uncertainty of the relative size of the largest coupling.
"""
import math

from pe_theory import Abstain, borrow, observable

relativity = borrow("status-quo", "modules/dynamics.py", only=[])        # two-body timing formulas; nothing is registered


def couplings(ctx, tensor_speed_ratio=1.0):
    """c1..c4 and the combinations that appear in the formulas.

    A variant of the theory may declare c1 and c3 only; c2 and c4 then follow from the two conditions
    that make alpha_1 and alpha_2 vanish (Jacobson, Eqs. 2.4-2.5).

    tensor_speed_ratio r: the spin-2 wave speed in the aether frame is 1/sqrt(1 - c13) (Jacobson, Eq. 4.1),
    so "the speed of gravity is r times the declared one" means 1 - c13 -> (1 - c13)/r^2, taken out of
    c3.  This is how the theory responds to a question that varies the speed of gravity."""
    p = ctx.parameters
    c1, c3 = p["c1"], p["c3"]
    c2 = p["c2"] if "c2" in p else (-2.0 * c1 ** 2 - c1 * c3 + c3 ** 2) / (3.0 * c1)
    c4 = p["c4"] if "c4" in p else -c3 ** 2 / c1
    c13 = 1.0 - (1.0 - (c1 + c3)) / tensor_speed_ratio ** 2
    c3 = c13 - c1
    return {"c1": c1, "c2": c2, "c3": c3, "c4": c4, "c13": c13, "c14": c1 + c4, "c123": c1 + c2 + c3,
            "largest": max(abs(c1), abs(c2), abs(c3), abs(c4))}


def preferred_frame_parameters(c):
    """alpha_1 and alpha_2 (Will, Eqs. 46-47; Jacobson, Eqs. 2.2-2.3)."""
    denominator = 2.0 * c["c1"] - c["c1"] ** 2 + c["c3"] ** 2
    alpha_1 = -8.0 * (c["c3"] ** 2 + c["c1"] * c["c4"]) / denominator
    alpha_2 = alpha_1 / 2.0 - (2.0 * c["c13"] - c["c14"]) * (c["c13"] + c["c14"] + 3.0 * c["c2"]) / (c["c123"] * (2.0 - c["c14"]))
    return alpha_1, alpha_2


@observable("gw.speed")
def gw_speed(inputs, ctx):
    """Spin-2 modes travel at 1/sqrt(1 - c13) in the aether rest frame (Jacobson, Eq. 4.1; Oost et al.,
    Eq. 3.4), at every frequency.  (The theory also has spin-1 and spin-0 waves with their own
    speeds; the signal compared with the gamma rays was the tensor one.)  The motion of the source
    and of the Earth through the aether changes the answer at relative order v/c times c13."""
    return {"c_over_vgw_minus_1": math.sqrt(1.0 - couplings(ctx)["c13"]) - 1.0}


@observable("gw.potential_delay")
def potential_delay(inputs, ctx):
    """Matter and light couple to the metric alone, with gamma = 1: light has the general-relativistic
    Shapiro delay.  The tensor wave travels at 1/sqrt(1 - c13) relative to the aether; for c13 = 0 its
    cone is the metric's and it is delayed like light.  For c13 != 0 the delay of the wave in a
    potential (where the aether is tilted and its own perturbation enters) is not given in a source
    on this machine."""
    if couplings(ctx)["c13"] != 0.0:
        raise Abstain("for c13 != 0 the propagation of the tensor mode through a static potential is not worked out in a source on this machine")
    return {"gw_minus_light_delay_s": 0.0}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """'In the weak-field, slow-motion limit ae-theory reduces to Newtonian gravity, with a value of
    Newton's constant G_N = G/(1 - c14/2)' (Jacobson, Eq. 2.1): the inverse-square law with a
    rescaled constant, which is the constant an ephemeris fits.  Nothing is left over."""
    return {"extra_acceleration_m_s2": 0.0}


def with_coupling_uncertainty(result, ctx):
    """General-relativistic outputs with an added relative uncertainty equal to the largest coupling."""
    outputs, extras = result
    scale = couplings(ctx)["largest"]
    sigma = {name: extras["sigma"][name] + scale * abs(value) for name, value in outputs.items()}
    return outputs, {"sigma": sigma}


@observable("binary.orbital_decay")
def orbital_decay(inputs, ctx):
    """For weak-field sources with alpha_1 = alpha_2 = 0 'all radiation is sourced by the quadrupole, as
    in GR', with power (G_N A / 5)(d^3 Q_ij/dt^3)^2, where A[c_i] 'reduces to unity in the case of GR'
    (Jacobson, Sec. 6.1); neutron stars add monopole and dipole terms through sensitivities that scale
    as c_i (Sec. 6.2).  Neither A nor the sensitivities are printed in a source on this machine.  The
    answer is the general-relativistic one; the correction, of relative order of the couplings, is
    returned as sigma."""
    return with_coupling_uncertainty(relativity.orbital_decay(inputs, ctx), ctx)


@observable("binary.post_keplerian")
def post_keplerian(inputs, ctx):
    """'All parameterized post-Newtonian parameters of ae-theory except the preferred frame parameters
    alpha_1,2 agree with those of GR for any choice of the c_i' (Jacobson, Sec. 2): beta = gamma = 1, so
    the first-order periastron advance, clock term and propagation delay are the general-relativistic
    ones up to preferred-frame and sensitivity corrections of the order of the couplings."""
    return with_coupling_uncertainty(relativity.post_keplerian_parameters(inputs, ctx), ctx)


@observable("freefall.self_gravity")
def self_gravity(inputs, ctx):
    """Nordtvedt parameter eta = 4 beta - gamma - 3 - (10/3) xi - alpha_1 + (2/3) alpha_2 - ... (Will, Eq. 66)
    with beta = gamma = 1 and xi = zeta_i = 0: eta = -alpha_1 + (2/3) alpha_2.  Equivalently the
    sensitivity of a weakly self-gravitating body is (alpha_1 - 2 alpha_2/3) times its binding energy
    fraction (Jacobson, Eq. 6.2)."""
    alpha_1, alpha_2 = preferred_frame_parameters(couplings(ctx))
    eta = -alpha_1 + 2.0 * alpha_2 / 3.0
    return {"acceleration_difference": (inputs["self_energy_weight_ratio"] - 1.0 + eta) * inputs["self_energy_fraction_difference"]}


@observable("gravity.constant_drift")
def constant_drift(inputs, ctx):
    """G_N = G/(1 - c14/2) locally and G_cosmo = G/(1 + (c13 + 3 c2)/2) in the Friedmann equation
    (Jacobson, Eqs. 2.1 and 3.2): two different constants, neither of which changes with time."""
    return {"gdot_over_g_per_yr": 0.0}


@observable("gravity.preferred_frame")
def preferred_frame(inputs, ctx):
    """alpha_1, alpha_2 from the couplings; xi = 0 ('the Whitehead parameter xi vanishes', Jacobson, Sec. 2).
    Neutron stars: the strong-field coefficients differ from these by terms proportional to the
    sensitivity, alpha_1-hat = alpha_1 + (8 + alpha_1) sigma and alpha_2-hat = alpha_2 (1 + sigma (1 + 8/alpha_1))
    for c13 = 0 (Oost et al., Eq. 3.24), and the sensitivity of a neutron star 'scales as c_i' but has
    not been computed.  For those cases the weak-field value is returned with that term, at sigma equal
    to the largest coupling, as the uncertainty."""
    c = couplings(ctx, inputs.get("gravity_to_light_speed_ratio", 1.0))
    alpha_1, alpha_2 = preferred_frame_parameters(c)
    values = {"alpha_1": alpha_1, "alpha_2": alpha_2, "xi": 0.0}
    wanted = {name: values[name] for name in ctx.outputs}
    if inputs["regime"] != "neutron star":
        return wanted
    shift = 8.0 * c["largest"]
    spread = {"alpha_1": shift, "alpha_2": shift * abs(alpha_2 / alpha_1) if alpha_1 else shift, "xi": 0.0}
    return wanted, {"sigma": {name: spread[name] for name in wanted}}
