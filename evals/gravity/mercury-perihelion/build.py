"""One case: the anomalous perihelion advance of Mercury, and a few planets that do not exist."""
import math

# Orbits with no measured answer (au, eccentricity): asked, not scored.  A theory answers; a table cannot.
FICTITIOUS = [(0.1, 0.3), (0.2, 0.05), (0.7, 0.6), (2.5, 0.9), (0.01, 0.1)]


def build(ctx):
    shared = ctx.pack_module()
    will = shared.load(ctx, "will2014")
    mercury = shared.load(ctx, "orbital_elements")["planets"]["mercury"]
    printed = will["perihelion"]["mercury"]
    beta = will["perihelion"]["beta_from_ephemerides"]
    gamma = will["shapiro_delay"]["cassini_2003"]
    j2 = will["perihelion"]["solar_j2"]

    coefficient = printed["coefficient_arcsec_per_century"]
    # Will (2014) Eq. (65) without the quadrupole term: omega-dot = coefficient * (2 + 2 gamma - beta) / 3
    multiplier = 1.0 + (2.0 * gamma["gamma_minus_1"] - beta["beta_minus_1"]) / 3.0
    sigma_fit = coefficient * math.hypot(2.0 * gamma["sigma"], beta["sigma"]) / 3.0
    # The coefficient is printed to 0.01: a uniform rounding error of half a unit of the last digit.
    sigma_rounding = 0.005 / math.sqrt(3.0)
    # Quadrupole of the Sun, removed with the helioseismic value: its uncertainty stays.
    sigma_j2 = coefficient * printed["j2_coefficient_per_1e-7"] * j2["sigma"] / 1e-7
    removed_j2 = coefficient * printed["j2_coefficient_per_1e-7"] * j2["value"] / 1e-7

    inputs = {
        "semi_major_axis_m": mercury["semi_major_axis_au"] * shared.AU,
        "eccentricity": mercury["eccentricity"],
        "orbital_period_s": mercury["sidereal_period_days"] * shared.DAY,
    }
    case = {
        "id": "mercury",
        "inputs": inputs,
        "targets": {"advance_arcsec_per_century": coefficient * multiplier},
        "sigma": {"advance_arcsec_per_century": math.sqrt(sigma_fit ** 2 + sigma_rounding ** 2 + sigma_j2 ** 2)},
        "meta": {"printed_coefficient": coefficient, "multiplier_minus_1": multiplier - 1.0,
                 "sigma_fit": sigma_fit, "sigma_rounding": sigma_rounding, "sigma_j2": sigma_j2,
                 "solar_quadrupole_term_removed_arcsec_per_century": removed_j2},
    }
    probes = []
    for a_au, eccentricity in FICTITIOUS:
        a = a_au * shared.AU
        probes.append({"inputs": {"semi_major_axis_m": a, "eccentricity": eccentricity,
                                  "orbital_period_s": shared.kepler_period_s(a, shared.GM_SUN)},
                       "n": {"advance_arcsec_per_century": 1}})
    return {"cases": [case], "probe_inputs": probes}
