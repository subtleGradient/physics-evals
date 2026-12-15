"""Nordstrom's scalar theory where gravity moves.

Field equation (Einstein-Fokker form): R = 24 pi G T / c^4 with g = phi^2 eta.  For a conformally
flat metric R = -6 box(phi) / phi^3 (flat d'Alembertian), so box(phi) = -(4 pi G / c^4) phi^3 T, and
in vacuum box(phi) = 0.

Point masses.  T = -sum m delta^4 / sqrt(-g) integrated over proper time, sqrt(-g) = phi^4 and
d(tau) = phi sqrt(1 - v^2/c^2) dt, so every power of phi cancels:

    box(phi) = (4 pi G / c^2) sum_a m_a sqrt(1 - v_a^2/c^2) delta^3(x - z_a(t)).           (*)

The theory is a massless scalar field in flat spacetime, linear, with the 'scalar charge'
m sqrt(1 - v^2/c^2); the action is -(c^4 / 8 pi G) Int (d phi)^2 d^4x - sum m c^2 Int phi sqrt(1 - v^2/c^2) dt
(two masses at rest then attract with energy -G m1 m2 / r, which fixes the normalization).  The
strong equivalence principle holds (Will, arXiv:1403.7377, p.29), so a self-gravitating star enters
(*) with its total mass and there is no dipole radiation.

Radiation.  Far from the source phi = 1 - G psi / (r c^2), and the retarded solution of (*),
expanded in multipoles, is

    psi = sum m (1 - v^2/2c^2) + n_i d/dt (sum m z_i)/c + (1/2c^2) n_i n_j d^2/dt^2 (sum m z_i z_j) + ...

The second term is the total momentum, constant.  With energy conservation the first is a constant
plus V/c^2, V = -G m1 m2 / r.  So at leading order

    d(psi)/dt = [ dV/dt + (1/2) n_i n_j d^3 M_ij/dt^3 ] / c^2 ,        M_ij = mu x_i x_j ,

a monopole and a quadrupole of the same order.  The energy flux of the scalar field is
(c^3 / 4 pi G) (d phi/dt)^2, so the power is (G / 4 pi c) Int (d psi/dt)^2 d(Omega), and with the
angular averages <n_i n_j> = delta_ij / 3 and <n_i n_j n_k n_l> = (three pairings) / 15:

    P = (G / c^5) [ A^2 + (2/3) A tr(B) + ( tr(B)^2 + 2 B_ij B_ij ) / 15 ],   A = dV/dt,  B = (1/2) d^3 M/dt^3.

For a circular orbit A = tr(B) = 0 and P is one sixth of the quadrupole power of general relativity.
No paper with this formula is on this machine; the derivation above is all there is, and the
unit tests of the dynamics pack check the circular limit and the angular averages numerically.
"""
import math

import numpy as np
from pe_theory import Abstain, observable


@observable("gw.speed")
def gw_speed(inputs, ctx):
    """Vacuum: box(phi) = 0 with the flat d'Alembertian.  Light follows the null cones of
    phi^2 eta, which are those of eta.  Scalar waves and light share one cone."""
    return {"c_over_vgw_minus_1": 0.0}


@observable("gw.potential_delay")
def potential_delay(inputs, ctx):
    """Scalar waves obey the flat wave equation (*) whatever static field is present (the equation is
    linear), and light follows the null cones of phi^2 eta, which are those of eta.  Neither signal is
    delayed by a potential, so the difference is zero.  (That neither is delayed at all is what
    light.shapiro_delay and binary.post_keplerian test.)"""
    return {"gw_minus_light_delay_s": 0.0}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """Static vacuum solution phi = 1 - GM/(r c^2), exactly; a slow test body feels
    -c^2 grad(ln phi) -> -GM/r^2 as c -> infinity.  Nothing is left over."""
    return {"extra_acceleration_m_s2": 0.0}


# --- binary pulsars (G = c = 1, seconds; see the module of the same name in theories/status-quo for the units) --

BETA, GAMMA = 1 / 2, -1          # PPN parameters read off (1 - U)^2 = 1 - 2U + 2 BETA U^2 and 1 + 2 GAMMA U


def orbital_frequency(inputs, ctx):
    return 2.0 * math.pi / (inputs["orbital_period_d"] * ctx.constants["day"])


def kepler_masses(inputs, ctx):
    """Kepler's third law with both projected orbits: a = x (1 + R) / sin i, M = n^2 a^3.  'sin i' is
    the eval's shapiro_shape, taken as geometry; this theory has no Shapiro delay to measure it with."""
    n = orbital_frequency(inputs, ctx)
    total = n * n * (inputs["projected_semi_major_axis_s"] * (1.0 + inputs["mass_ratio"]) / inputs["shapiro_shape"]) ** 3
    ratio = inputs["mass_ratio"]
    return total * ratio / (1.0 + ratio), total / (1.0 + ratio)


def scalar_power(n, e, m1, m2, samples=4 ** 6):
    """Orbit average of the monopole-plus-quadrupole formula of the module docstring, units c^5/G."""
    total = m1 + m2
    mu = m1 * m2 / total
    mean = 2.0 * math.pi * np.arange(samples) / samples
    ecc = mean.copy()
    for _ in range(60):
        ecc -= (ecc - e * np.sin(ecc) - mean) / (1.0 - e * np.cos(ecc))
    a = (total / n ** 2) ** (1.0 / 3.0)
    x, y = a * (np.cos(ecc) - e), a * math.sqrt(1.0 - e * e) * np.sin(ecc)
    harmonics = np.fft.fftfreq(samples, 1.0 / samples) * n

    def derivative(series, order):
        return np.fft.ifft((1j * harmonics) ** order * np.fft.fft(series)).real

    monopole = derivative(-m1 * m2 / np.hypot(x, y), 1)
    b_xx, b_yy, b_xy = (derivative(mu * q, 3) / 2.0 for q in (x * x, y * y, x * y))
    trace = b_xx + b_yy
    square = b_xx ** 2 + b_yy ** 2 + 2.0 * b_xy ** 2
    return float(np.mean(monopole ** 2 + 2.0 / 3.0 * monopole * trace + (trace ** 2 + 2.0 * square) / (3 * 5)))


@observable("binary.orbital_decay")
def orbital_decay(inputs, ctx):
    """Energy loss to scalar waves; (dP_b/dt)/P_b = -(3/2) P/|E| with E = -m1 m2/(2a).
    The masses cannot come from the periastron advance: this theory's advance is
    (2 + 2 GAMMA - BETA)/3 = -1/6 of Einstein's, a retreat, and the measured one is positive.  Where
    the mass ratio and the inclination are offered, Kepler's law gives the masses; otherwise there
    is no answer."""
    if "mass_ratio" not in inputs:
        raise Abstain("the periastron retreats in this theory, so no pair of positive masses reproduces the measured "
                      "advance; without a mass ratio and an inclination the masses are undetermined")
    n, e = orbital_frequency(inputs, ctx), inputs["eccentricity"]
    m1, m2 = kepler_masses(inputs, ctx)
    a = ((m1 + m2) / n ** 2) ** (1.0 / 3.0)
    return {"orbital_period_derivative": -3.0 / 2.0 * (2.0 * math.pi / n) * scalar_power(n, e, m1, m2) * 2.0 * a / (m1 * m2)}


@observable("binary.post_keplerian")
def post_keplerian(inputs, ctx):
    """Periastron: (2 + 2 GAMMA - BETA)/3 times the first-order two-body advance 3 (M n)^(2/3)/(1 - e^2)
    (Will, arXiv:1403.7377, Eq. 64, for a theory with no preferred-frame or conservation-law
    parameters).  Clock term: g_00 = -(1 - 2U) to first order and the orbit is Keplerian, exactly as in
    general relativity: gamma = e n^(-1/3) M^(-4/3) m_B (m_A + 2 m_B).  Propagation: light follows the
    null cones of flat spacetime, (1 + GAMMA)/2 = 0 times the relativistic delay."""
    n, e = orbital_frequency(inputs, ctx), inputs["eccentricity"]
    m_a, m_b = kepler_masses(inputs, ctx)
    total = m_a + m_b
    advance = (2 + 2 * GAMMA - BETA) / 3 * 3.0 * (total * n) ** (2.0 / 3.0) / (1.0 - e * e) * n
    values = {
        "periastron_advance_deg_per_yr": math.degrees(advance) * ctx.constants["julian_year"],
        "einstein_delay_s": e * n ** (-1.0 / 3.0) * total ** (-4.0 / 3.0) * m_b * (m_a + 2.0 * m_b),
        "shapiro_range_s": (1 + GAMMA) / 2 * m_b,
    }
    return {name: values[name] for name in ctx.outputs}


# --- self-gravitating bodies, the constancy of G, frames ---------------------------------------------

@observable("freefall.self_gravity")
def self_gravity(inputs, ctx):
    """Nordtvedt parameter from the PPN parameters of the static solution (Will, arXiv:1403.7377,
    Eq. 66, with no preferred-frame or conservation-law terms): eta = 4 BETA - GAMMA - 3 = 0.
    The theory is the standard example of a wrong theory that obeys the strong equivalence
    principle (Will, p.29).  The handle adds (r - 1) as in the definition of the eval."""
    eta = 4 * BETA - GAMMA - 3
    return {"acceleration_difference": (inputs["self_energy_weight_ratio"] - 1.0 + eta) * inputs["self_energy_fraction_difference"]}


@observable("gravity.constant_drift")
def constant_drift(inputs, ctx):
    """The coupling in (*) is a constant and the strong equivalence principle holds: the locally
    measured G does not depend on where or when the experiment is done."""
    return {"gdot_over_g_per_yr": 0.0}


@observable("gravity.preferred_frame")
def preferred_frame(inputs, ctx):
    """Equation (*) is Lorentz covariant with the same invariant speed as matter, and its source is a
    Lorentz scalar: no frame (alpha_1 = alpha_2 = 0), and no preferred-location term (xi = 0; the
    theory satisfies the strong equivalence principle).  If the d'Alembertian of (*) had the limiting
    speed r c instead, the potential of a body moving at b c would be, in the body's own
    coordinates, 1/sqrt(x^2 + q^2 rho^2) with q^2 = (1 - b^2/r^2)/(1 - b^2): alpha_2 = 1/r^2 - 1."""
    ratio = inputs.get("gravity_to_light_speed_ratio", 1.0)
    values = {"alpha_1": 0.0, "alpha_2": 1.0 / ratio ** 2 - 1.0, "xi": 0.0}
    return {name: values[name] for name in ctx.outputs}
