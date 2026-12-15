"""General relativity where gravity moves: waves, radiating binaries, self-gravitating bodies, frames.

Every answer is the leading order a working relativist computes; where an answer is a truncated
expansion the size of the next term is returned as the theory's own sigma.
"""
import math

import numpy as np
from pe_theory import observable


@observable("gw.speed")
def gw_speed(inputs, ctx):
    """Linearized vacuum field equations in harmonic gauge: the d'Alembertian of the background
    metric annihilates the perturbation.  The characteristics are the null cones of the metric
    that light follows, at every frequency (no scale appears) and over any distance (both signals
    cross the same curved background)."""
    return {"c_over_vgw_minus_1": 0.0}


@observable("gw.potential_delay")
def potential_delay(inputs, ctx):
    """In the geometric-optics limit a gravitational wave follows null geodesics of the background
    metric, as light does: both are delayed by 2 (GM/c^3) ln(D/r) on this path, and
    the difference vanishes for any potential."""
    return {"gw_minus_light_delay_s": 0.0}


def hubble_rate_per_s(ctx):
    return ctx.parameters["H0_km_s_mpc"] * 1e3 / (1e6 * ctx.constants["pc"])


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """Point mass in a universe with a cosmological constant (Schwarzschild-de Sitter): in the
    Newtonian limit  r'' = -GM/r^2 + (Lambda c^2 / 3) r,  and Lambda c^2 / 3 = Omega_Lambda H0^2
    in the flat model whose parameters this theory fits to the cosmology pack.  A push, about
    5e-24 m/s^2 at Saturn.  (The smooth dark matter of the Galaxy inside a planet's orbit is not
    part of the field of an isolated mass and is not added.)"""
    omega_lambda = 1.0 - ctx.parameters["Omega_m"]
    return {"extra_acceleration_m_s2": -omega_lambda * hubble_rate_per_s(ctx) ** 2 * inputs["orbit_radius_m"]}


# --- binary pulsars ----------------------------------------------------------------------------------
# Units: G = c = 1 with the second as the only unit, so a mass is the time G m / c^3 and a length is a
# light travel time.  The timing observables come in seconds already (the projected semi-major axis is
# a light travel time), so neither G nor c nor the solar mass is needed: the answers are pure numbers
# built from the inputs.

def orbital_frequency(inputs, ctx):
    return 2.0 * math.pi / (inputs["orbital_period_d"] * ctx.constants["day"])


def advance_per_radian(inputs, ctx):
    """k = (periastron advance) / (orbital frequency): the fraction of a turn by which the ellipse
    fails to close.  It is the small parameter of the post-Newtonian expansion, about (v/c)^2."""
    return math.radians(inputs["periastron_advance_deg_per_yr"]) / ctx.constants["julian_year"] / orbital_frequency(inputs, ctx)


def total_mass_from_advance(n, e, k):
    """First post-Newtonian two-body problem (Damour & Deruelle 1986, as used by Weisberg & Huang 2016, Eq. 16):
    k = 3 (M n)^(2/3) / (1 - e^2), solved for M."""
    return (k * (1.0 - e * e) / 3.0) ** (3.0 / 2.0) / n


def companion_from_einstein_delay(n, e, total, gamma):
    """gamma = e n^(-1/3) M^(-4/3) m_c (m_p + 2 m_c): time dilation plus redshift of the pulsar clock in
    the field of the companion (Blandford & Teukolsky 1976; Weisberg & Huang 2016, Eq. 17).  With m_p + 2 m_c = M + m_c this is a
    quadratic for m_c."""
    product = gamma * total ** (4.0 / 3.0) * n ** (1.0 / 3.0) / e
    return (math.sqrt(total ** 2 + 4.0 * product) - total) / 2.0


def companion_from_shape(n, x, total, sin_i):
    """Kepler's third law for the pulsar's own orbit: a_p = (m_c / M) (M / n^2)^(1/3), x = a_p sin i."""
    return x * (n * total) ** (2.0 / 3.0) / sin_i


def kepler_masses(n, x, ratio, sin_i):
    """Both masses from Kepler's third law and the two projected orbits: a = x (1 + R) / sin i, M = n^2 a^3."""
    total = n * n * (x * (1.0 + ratio) / sin_i) ** 3
    return total * ratio / (1.0 + ratio), total / (1.0 + ratio)


def kepler_orbit(n, e, total, samples=4 ** 6):
    """Relative orbit sampled uniformly in time over one period: (wavenumbers, x, y, r)."""
    mean = 2.0 * math.pi * np.arange(samples) / samples
    ecc = mean.copy()
    for _ in range(60):                                   # Newton's method on Kepler's equation
        ecc -= (ecc - e * np.sin(ecc) - mean) / (1.0 - e * np.cos(ecc))
    a = (total / n ** 2) ** (1.0 / 3.0)
    x, y = a * (np.cos(ecc) - e), a * math.sqrt(1.0 - e * e) * np.sin(ecc)
    harmonics = np.fft.fftfreq(samples, 1.0 / samples) * n        # angular frequencies k n
    return harmonics, x, y, np.hypot(x, y)


def time_derivative(series, harmonics, order):
    """Derivative of a periodic function sampled over one period, by Fourier series (exact for a band-limited signal)."""
    return np.fft.ifft((1j * harmonics) ** order * np.fft.fft(series)).real


def quadrupole_power(n, e, m1, m2):
    """Orbit-averaged power in gravitational waves, in units of c^5/G.

    Einstein's quadrupole formula, P = (1/5) <d^3 Q_ij/dt^3 d^3 Q_ij/dt^3>, with the trace-free mass
    quadrupole Q_ij = mu (x_i x_j - delta_ij r^2 / 3) of the relative Kepler orbit.  The third time
    derivatives are taken by Fourier series, which is the sum over harmonics of Peters and Mathews
    (1963) done numerically: it reproduces their closed form (1 + 73 e^2/24 + 37 e^4/96)/(1 - e^2)^(7/2)
    to rounding."""
    total = m1 + m2
    mu = m1 * m2 / total
    harmonics, x, y, r = kepler_orbit(n, e, total)
    trace = r * r / 3.0
    components = [(x * x - trace, 1.0), (y * y - trace, 1.0), (-trace, 1.0), (x * y, 2.0)]     # xx, yy, zz, xy (counted twice)
    return sum(weight * np.mean(time_derivative(mu * q, harmonics, 3) ** 2) for q, weight in components) / 5.0


def decay_rate(n, e, m1, m2, power):
    """dP_b/dt from an orbit-averaged energy loss: E = -m1 m2 / (2a) and P_b ~ a^(3/2) give
    (dP_b/dt) / P_b = -(3/2) power / |E|."""
    a = ((m1 + m2) / n ** 2) ** (1.0 / 3.0)
    return -3.0 / 2.0 * (2.0 * math.pi / n) * power * 2.0 * a / (m1 * m2)


def masses_from_timing(inputs, ctx, k):
    """(m_pulsar, m_companion) from the periastron advance and the second post-Keplerian parameter offered."""
    n, e = orbital_frequency(inputs, ctx), inputs["eccentricity"]
    total = total_mass_from_advance(n, e, k)
    if "einstein_delay_s" in inputs:
        companion = companion_from_einstein_delay(n, e, total, inputs["einstein_delay_s"])
    else:
        companion = companion_from_shape(n, inputs["projected_semi_major_axis_s"], total, inputs["shapiro_shape"])
    return total - companion, companion


@observable("binary.orbital_decay")
def orbital_decay(inputs, ctx):
    """Masses from the periastron advance (first post-Newtonian order) and from the Einstein delay or
    the Shapiro shape; then the quadrupole formula.  The mass ratio, where offered, is not needed.

    Truncation, returned as sigma.  The measured advance also contains a second post-Newtonian part,
    larger than the first by a factor of about 2k for comparable masses (5.9 to 11 times (M n)^(2/3)
    for eccentricities 0 to 0.6, against 2k = 6 to 9.7 times the same), and a spin-orbit part of the
    same order and opposite sign that depends on the pulsar's moment of inertia, which general
    relativity alone does not supply.  The radiation reaction has a next order of relative size k as
    well.  The sigma is the change of the answer when the advance is changed by the fraction 2k, plus
    2k of the answer."""
    n, e = orbital_frequency(inputs, ctx), inputs["eccentricity"]
    k = advance_per_radian(inputs, ctx)

    def answer(advance):
        m1, m2 = masses_from_timing(inputs, ctx, advance)
        return decay_rate(n, e, m1, m2, quadrupole_power(n, e, m1, m2))

    value = answer(k)
    sigma = abs(answer(k * (1.0 + 2.0 * k)) - value) + 2.0 * k * abs(value)
    return {"orbital_period_derivative": value}, {"sigma": {"orbital_period_derivative": sigma}}


def post_keplerian(inputs, ctx, light_coupling=1.0, advance_factor=1.0):
    """The three first-order timing parameters for the Kepler masses.  'light_coupling' is (1 + gamma_PPN)/2
    and 'advance_factor' is (2 + 2 gamma_PPN - beta_PPN)/3; both are 1 in general relativity (other metric
    theories that borrow this module pass their own)."""
    n, e = orbital_frequency(inputs, ctx), inputs["eccentricity"]
    m_a, m_b = kepler_masses(n, inputs["projected_semi_major_axis_s"], inputs["mass_ratio"], inputs["shapiro_shape"])
    total = m_a + m_b
    k = 3.0 * (total * n) ** (2.0 / 3.0) / (1.0 - e * e)
    values = {
        "periastron_advance_deg_per_yr": advance_factor * math.degrees(k * n) * ctx.constants["julian_year"],
        "einstein_delay_s": e * n ** (-1.0 / 3.0) * total ** (-4.0 / 3.0) * m_b * (m_a + 2.0 * m_b),
        "shapiro_range_s": light_coupling * m_b,
    }
    return values, k


@observable("binary.post_keplerian")
def post_keplerian_parameters(inputs, ctx):
    """Kepler masses, then: periastron advance k = 3 (M n)^(2/3)/(1 - e^2) per radian of orbit;
    Einstein delay gamma = e n^(-1/3) M^(-4/3) m_B (m_A + 2 m_B); Shapiro range r = m_B (all in
    seconds with G = c = 1).  The next post-Newtonian order is smaller by about 2k and is stated as sigma."""
    values, k = post_keplerian(inputs, ctx)
    wanted = {name: values[name] for name in ctx.outputs}
    return wanted, {"sigma": {name: 2.0 * k * abs(value) for name, value in wanted.items()}}


# --- self-gravitating bodies, the constancy of G, frames ---------------------------------------------

@observable("freefall.self_gravity")
def self_gravity(inputs, ctx):
    """Strong equivalence principle.  In general relativity the post-Newtonian equations of motion
    of self-gravitating bodies contain their total masses and nothing else about their interiors
    (Nordtvedt 1968; eta = 4 beta - gamma - 3 = 0 with beta = gamma = 1): gravitational binding energy
    falls like any other energy.  If it weighed r times what it resists acceleration, a body with
    self-energy fraction U/Mc^2 would fall with (1 + (r - 1) U/Mc^2) g."""
    excess = inputs["self_energy_weight_ratio"] - 1.0
    return {"acceleration_difference": excess * inputs["self_energy_fraction_difference"]}


@observable("gravity.constant_drift")
def constant_drift(inputs, ctx):
    """G is a coupling constant of the field equations; there is no field whose cosmic evolution
    could change it.  (The Sun's GM does fall, by mass loss: that is not a change of G.)"""
    return {"gdot_over_g_per_yr": 0.0}


@observable("gravity.preferred_frame")
def preferred_frame(inputs, ctx):
    """The field equations contain the metric and nothing else: no background field that could
    define a state of rest (alpha_1 = alpha_2 = 0) and no potential of distant matter beyond the
    metric itself (xi = 0), for weak fields and for neutron stars alike.
    alpha_2 is computed for a world with one more number, r = (limiting speed of the gravitational
    field)/(speed of light): the potential of a body moving at b c through the frame where both
    speeds are isotropic is the static potential boosted with the field's own speed, and in the
    body's coordinates (rods and clocks boosted with c) it is 1/sqrt(x^2 + q^2 rho^2) with
    q^2 = (1 - b^2/r^2)/(1 - b^2): weaker along the motion by the fraction (b^2/2)(1 - 1/r^2), which
    is the PPN term -alpha_2 w_i w_j U_ij with alpha_2 = 1/r^2 - 1.  Relativity is r = 1."""
    ratio = inputs.get("gravity_to_light_speed_ratio", 1.0)
    values = {"alpha_1": 0.0, "alpha_2": 1.0 / ratio ** 2 - 1.0, "xi": 0.0}
    return {name: values[name] for name in ctx.outputs}
