"""Gravity that moves: the model's own answers (version 0.2).

P = https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex

Until 0.1 this module postulated Einstein's equations for the symmetric part (departure F2) and borrowed the
status quo's calculation for everything here.  That import is now a separate row, asymmetric-tensor-fork-plus-gr.
This row answers with what the manuscripts themselves give (derivations/FIELD_EQUATION.md):

  near zone    the 00 and 0i components of the author's eq. 29 (P#L377) on his own tensor: Newton's potential
               and a gravitomagnetic potential, both constraints (Result 2)
  radiation    the scalar, "longitudinal" wave of P#L773-L830: box Phi = 4 pi G rho, speed c, quadrupole power
               (G/60c^5) <2 I'''_ij I'''_ij + (tr I''')^2>, one sixth of Einstein's for a circular orbit (Result 4).
               (Under eq. 29 with the printed tensor there is no wave at all, Result 2; the manuscripts' explicit
               statement is the longitudinal wave, so that is the one the cells carry.  Both readings fail.)
  clocks       d tau = alpha_s dt with alpha_s^2 = 1 - 2 G M/(r c^2) - v^2/c^2: gravity and motion deplete the
               same budget additively (P#L155)
  light        refraction in the index 1/alpha_s^2 (K2)

What the manuscripts do not give, and this module therefore does not answer: the field of two bodies at second
order (the periastron advance of comparable masses; the preferred-frame coefficients alpha_2 and xi).

Units for the binary: G = c = 1 and the second as the only unit, so a mass is the time G m/c^3.
"""
import math

import numpy as np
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
    """The author's assertion, not a derivation: on a loaded background (alpha_s < 1) longitudinal
    perturbations are bounded by "the optical phase speed v_c = alpha_s^2 c" (P#L424), and both kinds of wave
    have "the identical acoustic phase limit" (P#L844).  Read together: the wave and the light are held back
    alike by a potential.  (P#L820 applies the wave operator "across the Minkowski baseline"; read literally
    that would leave the wave undelayed, hundreds of days ahead of the light.)"""
    return {"gw_minus_light_delay_s": 0.0}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """F1 in the solar system: g - g_N = g_N / (exp(sqrt(g_N / a0)) - 1), which is below 1e-300 m/s^2 for
    every planet.  (The original answered zero because its switch is abrupt.)"""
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


def third_derivative_averages(e, samples=4096):
    """<I'''_ij I'''_ij> and <(tr I''')^2> over a Kepler orbit, for I_ij = x_i x_j in units a = 1 and mean motion 1.
    Sampled uniformly in the eccentric anomaly E; d/dt = (1 - e cos E)^-1 d/dE with d/dE by Fourier series;
    the time average weights each sample by (1 - e cos E)."""
    E = 2.0 * math.pi * np.arange(samples) / samples
    harmonics = np.fft.fftfreq(samples, 1.0 / samples)
    rate = 1.0 / (1.0 - e * np.cos(E))
    x, y = np.cos(E) - e, math.sqrt(1.0 - e * e) * np.sin(E)

    def third(values):
        for _ in range(3):
            values = rate * np.fft.ifft(1j * harmonics * np.fft.fft(values)).real
        return values

    xx, xy, yy = third(x * x), third(x * y), third(y * y)
    average = lambda values: float(np.mean(values / rate))
    return average(xx ** 2 + 2.0 * xy ** 2 + yy ** 2), average((xx + yy) ** 2)


def scalar_wave_decay(n, e, m1, m2):
    """dP_b/dt from the scalar wave, and its change if the source were the kinetic-energy density as well.

    Power (G = c = 1):  P = (1/60) <2 I'''_ij I'''_ij + (tr I''')^2>,  I_ij = mu x_i x_j  (derivations/FIELD_EQUATION.md, section 4)
    Orbit:              E = -m1 m2/(2a),  P_b ~ a^(3/2)  =>  (dP_b/dt)/P_b = -(3/2) P/|E|
    The manuscripts do not say whether the wave is sourced by rest mass or by energy.  With the kinetic energy
    in the source the monopole varies as (tr I''')/2 and the power becomes (1/30) I''':I''' + (13/30) (tr I''')^2;
    the difference is returned as the uncertainty of the answer.  It vanishes for a circular orbit."""
    total = m1 + m2
    mu = m1 * m2 / total
    a = (total / n ** 2) ** (1.0 / 3.0)
    full, trace = third_derivative_averages(e)
    scale = (mu * a * a * n ** 3) ** 2
    rate = lambda power: -1.5 * (2.0 * math.pi / n) * power * 2.0 * a / (m1 * m2)
    rest_mass = scale * (2.0 * full + trace) / 60.0
    with_kinetic = scale * (full / 30.0 + 13.0 * trace / 30.0)
    return rate(rest_mass), abs(rate(with_kinetic) - rate(rest_mass))


@observable("binary.orbital_decay")
def orbital_decay(inputs, ctx):
    """The medium's own radiation is the scalar wave: the orbit decays about six times more slowly than observed."""
    m1, m2 = kepler_masses(inputs, ctx)
    value, sigma = scalar_wave_decay(mean_motion(inputs, ctx), inputs["eccentricity"], m1, m2)
    return {"orbital_period_derivative": value}, {"sigma": {"orbital_period_derivative": sigma}}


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
    """The author's assertion: "gravity accelerates all topological defects identically regardless of mass or
    velocity" (P#L573).  A body is an aggregate of defects, each accelerated alike by the ambient gradient, so
    the model's own Nordtvedt parameter is zero; nothing is derived about the weight of field energy.  The
    eval's handle is added as the eval prescribes."""
    own_nordtvedt_parameter = 0.0
    return {"acceleration_difference": (inputs["self_energy_weight_ratio"] - 1.0 + own_nordtvedt_parameter) * inputs["self_energy_fraction_difference"]}


@observable("gravity.constant_drift")
def constant_drift(inputs, ctx):
    """The author's assertion: "the total tension of the spacetime manifold (c^4/G) acts as an invariant
    geometric constant" while the horizon grows (P#L294).  The quantities that depend on epoch are Lambda
    (P#L309) and a0 (P#L1677), not G."""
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
