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

What this module computes itself:
  in a line or two each, because it is a direct reading of a postulate: the speed and the path of gravitational
  waves (K1), the constancy of G, the absence of preferred-frame and Nordtvedt effects (L2);
  from the fork's own line element and clock factors (K2, K3): the three post-Keplerian timing parameters of a
  binary pulsar, with one adopted result about two bodies (below).  The numbers are general relativity's.
What it still BORROWS from theories/status-quo: the orbital decay of binary pulsars.  That needs the energy carried
by the waves, the quadrupole formula, which is a consequence of Einstein's equations and not of K2's line element.
The fork's one statement of its own here is the excess of the yield law F1.
"""
import math

import numpy as np
import pe_geodesics as geodesics
from pe_theory import borrow, observable

import medium

borrow("status-quo", "modules/dynamics.py", only=["binary.orbital_decay"])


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


# --- a binary pulsar in the fork's own line element ---------------------------------------------------------------------
# Units: G = c = 1 with the second as the only unit; a mass is the time G m / c^3 and a length a light travel time.

def binary_from_timing(inputs, ctx):
    """(orbital frequency, relative semi-major axis, m_A, m_B) from the period, the projected orbit of A, the ratio
    of the two projected orbits and the inclination: a = x_A (1 + R) / sin i, and the weak field of K2 gives
    Kepler's law n^2 a^3 = M for the relative orbit."""
    n = 2.0 * math.pi / (inputs["orbital_period_d"] * ctx.constants["day"])
    ratio = inputs["mass_ratio"]
    a = inputs["projected_semi_major_axis_s"] * (1.0 + ratio) / inputs["shapiro_shape"]
    total = n * n * a ** 3
    return n, a, total * ratio / (1.0 + ratio), total / (1.0 + ratio)


def periastron_advance_per_orbit(total, a, e):
    """Adopted, and it is a result about the field equations, not about K2: at first post-Newtonian order the relative
    orbit of two bodies advances as the orbit of a test body in the field of their total mass (Robertson 1938).  The
    advance of that test orbit is then the exact geodesic of the printed line element."""
    return float(geodesics.perihelion_advance(medium.areal_metric(total, 1.0), a * (1.0 - e), a * (1.0 + e)))


def einstein_delay(n, a, e, pulsar, companion, samples=4 ** 6):
    """Amplitude of the periodic part of (coordinate time - the pulsar's own time) over an orbit.

    The pulsar's clock runs at alpha_s(r) of the companion's field (K2) times alpha_s(v) of its own motion (K3), with
    r = a (1 - e cos u) and v = (m_B / M) times the relative speed, v_rel^2 = M (2 / r - 1 / a).  The accumulated lag
    minus its mean drift is gamma sin(u); gamma is read off by projecting on sin(u)."""
    total = pulsar + companion
    u = np.linspace(0.0, 2.0 * math.pi, samples + 1)
    r = a * (1.0 - e * np.cos(u))
    time_per_u = (1.0 - e * np.cos(u)) / n
    speed = companion / total * np.sqrt(total * (2.0 / r - 1.0 / a))
    lag_rate = (1.0 - np.sqrt(1.0 - 2.0 * companion / r) * medium.admittance(speed)) * time_per_u
    step = u[1] - u[0]
    lag = np.concatenate([[0.0], np.cumsum((lag_rate[1:] + lag_rate[:-1]) / 2.0) * step])
    time = (u - e * np.sin(u)) / n
    periodic = lag - lag[-1] * time / time[-1]
    weights = periodic * np.sin(u)
    return float(np.sum((weights[1:] + weights[:-1]) / 2.0) * step / math.pi)


def shapiro_range(companion):
    """Light passing the companion at impact parameter b is late by -2 r ln(b) + constant in the timing model.  The
    coefficient is read off from the null geodesics of the printed line element at two impact parameters, far
    enough out for the weak field and far enough in from the end points (the one-way excess goes as 4 r ln(1 / b))."""
    metric = medium.areal_metric(companion, 1.0)
    far, near, wide = 1e9 * companion, 1e5 * companion, 2e5 * companion
    excess = [float(geodesics.shapiro_excess(metric, far, far, b, 1.0)) for b in (near, wide)]
    return (excess[0] - excess[1]) / (4.0 * math.log(wide / near))


@observable("binary.post_keplerian")
def post_keplerian(inputs, ctx):
    """The three timing parameters from K2 and K3, computed here.  They equal general relativity's first-order
    values, as they must: the printed line element is Schwarzschild's.  The next order is smaller by about twice the
    advance per radian, and that is the stated uncertainty (the same allowance the status quo states)."""
    n, a, pulsar, companion = binary_from_timing(inputs, ctx)
    e = inputs["eccentricity"]
    advance = periastron_advance_per_orbit(pulsar + companion, a, e)
    values = {
        "periastron_advance_deg_per_yr": math.degrees(advance) * n / (2.0 * math.pi) * ctx.constants["julian_year"],
        "einstein_delay_s": einstein_delay(n, a, e, pulsar, companion),
        "shapiro_range_s": shapiro_range(companion),
    }
    wanted = {name: values[name] for name in ctx.outputs}
    return wanted, {"sigma": {name: advance / math.pi * abs(value) for name, value in wanted.items()}}
