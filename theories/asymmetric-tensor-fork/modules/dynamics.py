"""Gravity that moves: the model's own answers (version 0.3).

P = https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex

Until 0.1 this module postulated Einstein's equations for the symmetric part (departure F2) and borrowed the
status quo's calculation for everything here; that hybrid was later a row of its own and is deleted (2026-12-20).
This row answers with what the manuscripts themselves give (derivations/FIELD_EQUATION.md):

  near zone    the 00 and 0i components of the author's eq. 29 (P#L377) on his own tensor: Newton's potential
               and a gravitomagnetic potential, both constraints (Result 2)
  radiation    not answered since 0.3.  0.2 used the scalar, "longitudinal" wave of P#L773-L830 (one sixth of
               Einstein's power; it failed).  On 2026-12-16 the author withdrew the longitudinal wave and moved
               radiation to the transverse-traceless shear h_ij^TT, adding that its spin-2 wave equation is still
               open (#132, https://github.com/lilalittle/asymmetric-tensor/issues/132#issuecomment-7763280464).
  clocks       d tau = alpha_s dt with alpha_s^2 = 1 - 2 G M/(r c^2) - v^2/c^2: gravity and motion deplete the
               same budget additively (P#L155); the first power is confirmed by the author (#131 item 1)
  light        refraction in the index 1/alpha_s^2 (K2)

What the manuscripts do not give, and this module therefore does not answer: radiation (above), and the field of
two bodies at second order (the periastron advance of comparable masses; the preferred-frame coefficients alpha_2
and xi).

Units for the binary: G = c = 1 and the second as the only unit, so a mass is the time G m/c^3.
"""
import math

from pe_theory import Abstain, observable

import medium

SECOND_ORDER = ("out of scope: needs the field of two bodies at second order; the author's field equation (eq. 29) is linear "
                "and its completion would be Einstein's equations")


@observable("gw.speed")
def gw_speed(inputs, ctx):
    """Kept: "longitudinal volumetric strain (gravity) and transverse rotational strain (electromagnetism)
    are forced to propagate at the identical acoustic phase limit of the continuum (c)", P#L839-L844."""
    return {"c_over_vgw_minus_1": 0.0}


@observable("gw.potential_delay")
def potential_delay(inputs, ctx):
    """Not answered.  Two sentences of the manuscripts bear on it and point in opposite directions:
    on a loaded background "longitudinal perturbations [stay] below the optical phase speed v_c = alpha_s^2 c"
    (P#L424, said of the divergence of the stress tensor, not of a wave crossing a galaxy), which read
    generously would delay the wave as light is delayed; and the wave operator is applied "across the
    Minkowski baseline" (P#L820), which read literally leaves the wave undelayed, hundreds of days ahead of the
    light.  Version 0.2 first answered "equal delay" from the first sentence; the reviewer pointed out that the
    choice between the two was made knowing which one passes.  The original row abstains for the same reason."""
    raise Abstain("out of scope: the manuscripts give gravitational waves a speed in vacuum and no statement about their delay in a potential "
                  "(P L424 and P L820 point in opposite directions)")


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """The yield law in the solar system: every planet is in Zone 1 (g_N far above a0), where the law is Newton's
    exactly, so the extra acceleration is zero.  The original row answers zero for the same reason."""
    newtonian = inputs["gm_m3_s2"] / inputs["orbit_radius_m"] ** 2
    return {"extra_acceleration_m_s2": float(medium.excess(newtonian, medium.yield_acceleration(ctx)))}


# --- binaries -----------------------------------------------------------------------------------------

def mean_motion(inputs, ctx):
    return 2.0 * math.pi / (inputs["orbital_period_d"] * ctx.constants["day"])


def kepler_masses(inputs, ctx):
    """(m_A, m_B) from Kepler's third law and the two projected orbits: a = x_A (1 + R)/sin i, M = n^2 a^3.
    Newtonian, which is the near zone of the model.  Needs the mass ratio; where the eval offers only the
    periastron advance the masses cannot be had without a second-order two-body calculation."""
    if "mass_ratio" not in inputs:
        raise Abstain(SECOND_ORDER + " (here: to turn the periastron advance into the masses)")
    n, ratio = mean_motion(inputs, ctx), inputs["mass_ratio"]
    total = n * n * (inputs["projected_semi_major_axis_s"] * (1.0 + ratio) / inputs["shapiro_shape"]) ** 3
    return total * ratio / (1.0 + ratio), total / (1.0 + ratio)


RADIATION = ("todo: a sourced wave equation for the transverse-traceless shear h_ij^TT, to which the author moved gravitational "
             "radiation on 2026-12-16 (#132), and its energy flux; he states that the spin-2 wave equation is still open (#129).  "
             "0.2 answered with the scalar wave he has withdrawn")


@observable("binary.orbital_decay")
def orbital_decay(inputs, ctx):
    """Not answered since 0.3 (0.2: the scalar wave, one sixth of the observed decay; withdrawn with the wave)."""
    raise Abstain(RADIATION)


@observable("binary.orbital_decay_from_masses")
def orbital_decay_from_masses(inputs, ctx):
    """Not answered since 0.3, for the same reason as binary.orbital_decay."""
    raise Abstain(RADIATION)


@observable("gw.dispersion_amplitude")
def gw_dispersion_amplitude(inputs, ctx):
    """Kept: gravitational and electromagnetic waves "propagate at the identical acoustic phase limit of the
    continuum (c)" (P#L839-L844), whatever the frequency: E^2 = p^2 c^2, no extra term.

    The printed action has a second branch that the manuscripts do not discuss.  L = S box S - r_c^2 (box S)^2
    (P#L773-L790) gives box (1 - r_c^2 box) S = 0 in vacuum: the waves at c, and a mode with
    omega^2 = c^2 k^2 + c^2 / r_c^2.  The detected waves are taken to be the first, as the manuscripts say."""
    return {"dispersion_amplitude": 0.0}


@observable("binary.post_keplerian")
def post_keplerian_parameters(inputs, ctx):
    """Two of the three parameters follow from the one-body statements on a Newtonian orbit.

    Einstein delay.  The pulsar's clock runs at d tau/dt = alpha_s = 1 - m_B/r - v_A^2/2 (P#L155 to first order),
    with r the separation and v_A = (m_B/M) v the pulsar's speed about the centre of mass.  On the Kepler orbit
    v^2 = M (2/r - 1/a), so the varying part is -(m_B/r)(1 + m_B/M), and the integral of (a/r - 1) dt is
    (e/n) sin u:  gamma = e n^(-1/3) M^(-4/3) m_B (m_A + 2 m_B).
    Shapiro range.  Light passing B is delayed by the index 1/alpha_s^2 = 1 + 2 m_B/r: -2 m_B ln(...), r = m_B.
    Periastron advance.  Not answered: the printed line element is the field of one body."""
    if "periastron_advance_deg_per_yr" in ctx.outputs:
        raise Abstain(SECOND_ORDER)
    n, e = mean_motion(inputs, ctx), inputs["eccentricity"]
    m_a, m_b = kepler_masses(inputs, ctx)
    total = m_a + m_b
    values = {"einstein_delay_s": e * n ** (-1.0 / 3.0) * total ** (-4.0 / 3.0) * m_b * (m_a + 2.0 * m_b),
              "shapiro_range_s": m_b}
    weak = (total * n) ** (2.0 / 3.0)                       # (v/c)^2 of the orbit: the size of the next order
    wanted = {name: values[name] for name in ctx.outputs}
    return wanted, {"sigma": {name: weak * abs(value) for name, value in wanted.items()}}


# --- self-gravitating bodies, the constancy of G, frames ---------------------------------------------

@observable("freefall.self_gravity")
def self_gravity(inputs, ctx):
    """Not answered.  "Gravity accelerates all topological defects identically regardless of mass or velocity"
    (P#L573) is the weak equivalence principle for test bodies.  The Nordtvedt test asks whether gravitational
    binding energy falls like other mass, and nothing in the manuscripts says so; the linear scalar equation
    cannot decide it (docs/GAPS.md).  The original row abstains with the same reason."""
    raise Abstain("out of scope: the weak equivalence principle is asserted for defects; nothing is said about gravitational self-energy")


@observable("gravity.constant_drift")
def constant_drift(inputs, ctx):
    """The author's assertion: "the total tension of the spacetime manifold (c^4/G) acts as an invariant
    geometric constant" while the horizon grows (P#L294).  The quantities that depend on epoch are Lambda
    (P#L309) and a0 (P#L1677), not G.  (The original row abstains here; its extraction did not use P#L294.)"""
    return {"gdot_over_g_per_yr": 0.0}


@observable("gravity.preferred_frame")
def preferred_frame(inputs, ctx):
    """alpha_1 in a weak field.  g_0i is first order in G, so it is fixed by the 0i component of eq. 29 (P#L377),
    which contains the Minkowski metric and no rest frame u_mu: the gravitomagnetic potential of a body is the
    same function of its velocity in every inertial frame, alpha_1 = 0.  This is Einstein's linear equation
    (marked same_physics_as).  alpha_2 and xi sit in g_00 at second order, and strong fields are beyond a linear
    equation: not answered.  The tensor itself carries u_mu (P#L172); whether it enters at second order is not
    stated anywhere."""
    if list(ctx.outputs) != ["alpha_1"] or inputs.get("regime") != "weak field":
        raise Abstain(SECOND_ORDER)
    return {"alpha_1": 0.0}
