"""Shared by the evals of the dynamics pack: data files, constants of the reductions, reduction formulas.

The pack asks what a static field cannot answer: how fast gravity travels, how
binaries lose energy, whether self-gravitating bodies fall like test bodies,
whether a rest frame shows.  Almost none of these is published as "the quantity
was X +- dX".  They are published as bounds, as fitted multipliers of a
standard formula, or as parameters of a timing model.  Every step from a
published number to a scored target is a function in this file, with its
source, so that what the data reduction assumed can be read in one place.

No number from a paper is typed here.  They are in data/gravity-tests/ (typed
and machine-checked by the gravity pack) and data/dynamics-tests/ (typed by
this pack; python3 evals/dynamics/check_typed_numbers.py).
"""
import math
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from harness.constants import CONSTANTS  # noqa: E402

C = CONSTANTS["c"][0]
G = CONSTANTS["G"][0]
GM_SUN = CONSTANTS["GM_sun"][0]
AU = CONSTANTS["au"][0]
PC = CONSTANTS["pc"][0]
ARCSEC = CONSTANTS["arcsec"][0]
DAY = CONSTANTS["day"][0]
JULIAN_YEAR = CONSTANTS["julian_year"][0]
MPC = 1.0e6 * PC
T_SUN = GM_SUN / C ** 3                   # G M_sun / c^3 in seconds (nominal solar mass parameter)

_CACHE = {}


def load(ctx, name, source="gravity-tests"):
    """data/<source>/<name>.yaml"""
    key = (source, name)
    if key not in _CACHE:
        _CACHE[key] = yaml.safe_load(ctx.data(f"{source}/{name}.yaml").read_text(encoding="utf-8"))
    return _CACHE[key]


def own(ctx, name):
    """data/dynamics-tests/<name>.yaml"""
    return load(ctx, name, "dynamics-tests")


def symmetric(entry):
    """[value, sigma] or [value, +, -]  ->  (value, sigma); asymmetric errors are averaged."""
    if len(entry) == 2:
        return float(entry[0]), float(entry[1])
    value, plus, minus = entry
    return float(value), 0.5 * (float(plus) + float(minus))


# --- gravitational-wave speed from one coincident event --------------------------------------------

def slowness_window(arrival_delay_s, emission_lags_s, distance_mpc):
    """c/v_gw - 1 for the two ends of an assumed window of emission lags.

    The light left  lag  seconds after the gravitational wave and arrived  delay  seconds after
    it, so the wave took  lag - delay  seconds longer than the light over the distance D:
        c/v_gw - 1 = (lag - delay) c / D        (first order in the difference).
    """
    light_time = distance_mpc * MPC / C
    return [(lag - arrival_delay_s) / light_time for lag in emission_lags_s]


def keplerian_delay_per_unit_coupling_s(gm_m3_s2, inner_radius_m, distance_m):
    """-(1/c^3) Int U dl for U = -GM/r along a radial path from 'distance' in to 'inner_radius':
    (GM/c^3) ln(distance / inner_radius).  The Shapiro delay of a signal is (1 + gamma) times this
    (arXiv:1710.05834, Eq. 3); general relativity has gamma = 1 for light and for gravitational waves."""
    return gm_m3_s2 / C ** 3 * math.log(distance_m / inner_radius_m)


def box_as_gaussian(lo, hi, extra_sigma=0.0):
    """Mean and standard deviation of a flat distribution on [lo, hi], with an independent Gaussian error added."""
    return 0.5 * (lo + hi), math.sqrt((hi - lo) ** 2 / 12.0 + extra_sigma ** 2)


# --- an extra sunward acceleration from a bound on the turning of a perihelion ---------------------

def mean_motion_rad_s(period_days):
    return 2.0 * math.pi / (period_days * DAY)


def mas_per_yr_to_rad_s(rate):
    return rate * 1.0e-3 * ARCSEC / JULIAN_YEAR


def perihelion_rate_of_uniform_acceleration(extra_m_s2, semi_major_axis_m, eccentricity, mean_motion):
    """Secular perihelion rate (rad/s) caused by a small constant sunward acceleration A.

    Lagrange's planetary equation for a radial disturbing acceleration R(r) (outward positive):
        d(omega)/dt = -sqrt(1 - e^2) / (n a e) * <R cos f>,
    and for R = -A the time average <cos f> = -e gives  -A sqrt(1 - e^2) / (n a):  an extra pull
    that does not fall off makes the perihelion retreat.  For A ~ r^k the average is
    -A(a) sqrt(1 - e^2) (1 + k/2) / (n a) to lowest order in e: a perihelion measures
    A + (r/2) dA/dr, and is blind to k = -2 (a change of GM).
    """
    return -extra_m_s2 * math.sqrt(1.0 - eccentricity ** 2) / (mean_motion * semi_major_axis_m)


def uniform_acceleration_of_perihelion_rate(rate_rad_s, semi_major_axis_m, eccentricity, mean_motion):
    """Inverse of the above: the constant sunward acceleration that turns the perihelion at the given rate."""
    return -rate_rad_s * mean_motion * semi_major_axis_m / math.sqrt(1.0 - eccentricity ** 2)


def perihelion_rate_numerical(acceleration, semi_major_axis_m, eccentricity, mean_motion, points=4096):
    """The same average for an arbitrary extra sunward acceleration A(r), by quadrature over one orbit
    (used by the unit tests to check the closed form and the (1 + k/2) rule)."""
    total = 0.0
    for index in range(points):
        mean_anomaly = 2.0 * math.pi * (index + 0.5) / points
        ecc_anomaly = mean_anomaly
        for _ in range(50):
            ecc_anomaly -= (ecc_anomaly - eccentricity * math.sin(ecc_anomaly) - mean_anomaly) / (1.0 - eccentricity * math.cos(ecc_anomaly))
        radius = semi_major_axis_m * (1.0 - eccentricity * math.cos(ecc_anomaly))
        cos_f = (math.cos(ecc_anomaly) - eccentricity) / (1.0 - eccentricity * math.cos(ecc_anomaly))
        total += acceleration(radius) * cos_f
    return math.sqrt(1.0 - eccentricity ** 2) / (mean_motion * semi_major_axis_m * eccentricity) * total / points


# --- binary pulsars: the timing formulas of general relativity ---------------------------------------
# Used by the evals ONLY to carry the uncertainty of the inputs over to the data side (the response of
# the prediction to each input, d ln(output)/d ln(input)), never to make a target.  The unit tests
# also use them to check that the typed numbers reproduce the papers' own general-relativistic values.
# Masses in solar masses (units of GM_sun/c^3 = T_SUN seconds), periods in days, angles in degrees.

def orbital_frequency(period_d):
    return 2.0 * math.pi / (period_d * DAY)


def deg_per_yr_to_rad_s(rate):
    return math.radians(rate) / JULIAN_YEAR


def gr_periastron_advance_deg_per_yr(period_d, e, total_mass):
    """First post-Newtonian: 3 n^(5/3) (T M)^(2/3) / (1 - e^2)   (Weisberg & Huang 2016, Eq. 16)."""
    n = orbital_frequency(period_d)
    return math.degrees(3.0 * n ** (5.0 / 3.0) * (T_SUN * total_mass) ** (2.0 / 3.0) / (1.0 - e * e)) * JULIAN_YEAR


def gr_total_mass_from_advance(period_d, e, advance_deg_per_yr):
    n = orbital_frequency(period_d)
    k = deg_per_yr_to_rad_s(advance_deg_per_yr) / n
    return (k * (1.0 - e * e) / 3.0) ** 1.5 / (n * T_SUN)


def gr_einstein_delay_s(period_d, e, m_pulsar, m_companion):
    """gamma = e n^(-1/3) T^(2/3) M^(-4/3) m_c (m_p + 2 m_c)   (Weisberg & Huang 2016, Eq. 17)."""
    n = orbital_frequency(period_d)
    total = m_pulsar + m_companion
    return e * n ** (-1.0 / 3.0) * T_SUN ** (2.0 / 3.0) * total ** (-4.0 / 3.0) * m_companion * (m_pulsar + 2.0 * m_companion)


def gr_companion_mass_from_einstein_delay(period_d, e, total_mass, gamma_s):
    n = orbital_frequency(period_d)
    k = gamma_s * total_mass ** (4.0 / 3.0) * n ** (1.0 / 3.0) / (e * T_SUN ** (2.0 / 3.0))      # = m_c (M + m_c)
    return 0.5 * (-total_mass + math.sqrt(total_mass ** 2 + 4.0 * k))


def gr_shapiro_range_s(m_companion):
    return T_SUN * m_companion


def gr_sin_i(period_d, x_s, total_mass, m_companion):
    """s = x n^(2/3) M^(2/3) / (T^(1/3) m_c): Kepler's third law and the mass function."""
    n = orbital_frequency(period_d)
    return x_s * n ** (2.0 / 3.0) * total_mass ** (2.0 / 3.0) / (T_SUN ** (1.0 / 3.0) * m_companion)


def gr_orbital_decay(period_d, e, m_pulsar, m_companion):
    """Quadrupole formula averaged over a Kepler orbit (Peters & Mathews; Weisberg & Huang 2016, Eq. 22)."""
    n = orbital_frequency(period_d)
    total = m_pulsar + m_companion
    enhancement = (1.0 + 73.0 / 24.0 * e ** 2 + 37.0 / 96.0 * e ** 4) / (1.0 - e * e) ** 3.5
    return -192.0 * math.pi / 5.0 * (n * T_SUN) ** (5.0 / 3.0) * enhancement * m_pulsar * m_companion / total ** (1.0 / 3.0)


def kepler_masses(period_d, x_s, mass_ratio, sin_i):
    """(m_A, m_B) in solar masses from Kepler's third law alone.

    a_A = c x / sin i, a_B = R a_A (R = m_A/m_B = x_B/x_A), G M = n^2 (a_A + a_B)^3.
    No post-Keplerian parameter and no theory of gravity beyond its Newtonian limit enters,
    except through the meaning of 'sin i' (see the evals' theory_laden lists).
    """
    n = orbital_frequency(period_d)
    separation_s = x_s * (1.0 + mass_ratio) / sin_i
    total = n * n * separation_s ** 3 / T_SUN
    return total * mass_ratio / (1.0 + mass_ratio), total / (1.0 + mass_ratio)


def gr_decay_from_advance_and_einstein_delay(period_d, e, advance, gamma_s):
    total = gr_total_mass_from_advance(period_d, e, advance)
    companion = gr_companion_mass_from_einstein_delay(period_d, e, total, gamma_s)
    return gr_orbital_decay(period_d, e, total - companion, companion)


def gr_decay_from_advance_and_shape(period_d, e, x_s, advance, sin_i):
    total = gr_total_mass_from_advance(period_d, e, advance)
    n = orbital_frequency(period_d)
    companion = x_s * n ** (2.0 / 3.0) * total ** (2.0 / 3.0) / (T_SUN ** (1.0 / 3.0) * sin_i)
    return gr_orbital_decay(period_d, e, total - companion, companion)


def propagated_sigma(function, values, sigmas, step=1.0e-6):
    """sqrt(sum_i (df/dx_i sigma_i)^2) by central differences; inputs taken as uncorrelated.
    Returns (sigma, {input: contribution})."""
    parts = {}
    for name, sigma in sigmas.items():
        if not sigma:
            continue
        h = abs(values[name]) * step
        up, down = dict(values), dict(values)
        up[name] += h
        down[name] -= h
        parts[name] = abs((function(**up) - function(**down)) / (2.0 * h)) * sigma
    return math.sqrt(sum(value ** 2 for value in parts.values())), parts
