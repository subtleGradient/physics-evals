"""Three cases: two analyses of the eccentric Galileo satellites, and Gravity Probe A as a bound."""
import math

GALILEO_SHARED_DATA_FACTOR = math.sqrt(2.0)     # two analyses of the same two satellites: together they weigh as one

# Questions with no measured answer: (GM / GM_earth, lower radius in m, upper radius in m).
OFF_GRID = [(1.0, 6.4e6, 6.4e6 + 22.5), (3.33e5, 6.957e8, 1.496e11), (3.33e5, 1.2e4, 1.0e5), (1.0, 7.0e6, 4.2e7)]


def build(ctx):
    shared = ctx.pack_module()
    galileo = shared.load(ctx, "galileo2018")
    will = shared.load(ctx, "will2014")
    delva, herrmann = galileo["delva2018"], galileo["herrmann2018"]
    from astropy.constants import R_earth           # IAU 2015 nominal equatorial radius
    ground = R_earth.to_value("m")

    # The papers give the eccentricity and "around 13 hours"; the semi-major axis follows from Kepler's law.
    semi_major_axis = (shared.GM_EARTH * (delva["orbital_period_hours"] * 3600.0 / (2.0 * math.pi)) ** 2) ** (1.0 / 3.0)
    rows = [
        ("galileo-delva2018", semi_major_axis * (1.0 - delva["eccentricity"]), semi_major_axis * (1.0 + delva["eccentricity"]),
         delva["alpha"], delva["sigma"] * GALILEO_SHARED_DATA_FACTOR, "perigee and apogee of GSAT-0201/0202, e = 0.162"),
        ("galileo-herrmann2018", semi_major_axis * (1.0 - herrmann["eccentricity"]), semi_major_axis * (1.0 + herrmann["eccentricity"]),
         herrmann["alpha_redshift_only"], herrmann["sigma_redshift_only"] * GALILEO_SHARED_DATA_FACTOR, "the same satellites, e = 0.16 as printed"),
        ("gravity-probe-a-1976", ground, ground + 1000.0 * will["redshift"]["gravity_probe_a"]["altitude_km"],
         0.0, delva["gravity_probe_a_limit"], "ground to the top of the rocket's flight; central value not published in any file here, taken as 0"),
    ]
    cases = []
    for case_id, lower, upper, alpha, sigma_alpha, geometry in rows:
        # Delva et al. (2018) Eq. (1): z = (1 + alpha) Delta U / c^2
        unit = shared.redshift_first_order(shared.GM_EARTH, lower, upper)
        cases.append({
            "id": case_id,
            "inputs": {"gm_m3_s2": shared.GM_EARTH, "lower_radius_m": lower, "upper_radius_m": upper},
            "targets": {"fractional_frequency_shift": unit * (1.0 + alpha)},
            "sigma": {"fractional_frequency_shift": unit * sigma_alpha},
            "meta": {"alpha": alpha, "sigma_alpha_used": sigma_alpha, "first_order_formula": unit, "geometry": geometry},
        })
    probes = [{"inputs": {"gm_m3_s2": scale * shared.GM_EARTH, "lower_radius_m": lower, "upper_radius_m": upper},
               "n": {"fractional_frequency_shift": 1}} for scale, lower, upper in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
