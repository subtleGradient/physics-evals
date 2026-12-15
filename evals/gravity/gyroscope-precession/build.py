"""Three cases: Gravity Probe B (geodetic and frame-dragging) and the de Sitter precession of the Earth-Moon system."""
import math


def build(ctx):
    shared = ctx.pack_module()
    gpb = shared.load(ctx, "gpb2011")
    will = shared.load(ctx, "will2014")["gyroscopes"]["gravity_probe_b"]
    llr = shared.load(ctx, "llr")["williams2004"]
    mas_per_yr = shared.ARCSEC * 1e-3 / shared.JULIAN_YEAR          # rad/s

    # Neither the radius of the orbit nor the angular momentum of the Earth is printed in a file on this
    # machine.  Both are recovered from the experimenters' own general-relativistic predictions by inverting
    # the textbook first-order formulas (see _shared.py and the README).
    predicted = gpb["gr_prediction"]
    declination = math.radians(will["guide_star_declination_deg"])
    radius = (1.5 * shared.GM_EARTH ** 1.5 / (shared.C ** 2 * abs(predicted["geodetic_mas_per_yr"]) * mas_per_yr)) ** 0.4
    spin_per_mass = (2.0 * shared.C ** 2 * radius ** 3 * abs(predicted["frame_dragging_mas_per_yr"]) * mas_per_yr
                     / (shared.GM_EARTH * math.cos(declination)))
    assert abs(shared.geodetic_first_order_rad_s(shared.GM_EARTH, radius) / mas_per_yr + predicted["geodetic_mas_per_yr"]) < 1e-6
    assert abs(shared.lense_thirring_polar_rad_s(shared.GM_EARTH, radius, spin_per_mass, declination) / mas_per_yr
               + predicted["frame_dragging_mas_per_yr"]) < 1e-6

    from astropy.constants import R_earth                            # IAU 2015 nominal equatorial radius, for the cross-check only
    nominal_radius = R_earth.to_value("m") + 1000.0 * gpb["orbit"]["altitude_km"]
    measured = gpb["joint_result"]
    de_sitter = shared.geodetic_first_order_rad_s(shared.GM_SUN, shared.AU) / mas_per_yr
    cases = [
        {
            "id": "gpb-geodetic",
            "inputs": {"gm_m3_s2": shared.GM_EARTH, "orbit_radius_m": radius},
            "targets": {"geodetic_mas_per_yr": abs(measured["geodetic_mas_per_yr"])},
            "sigma": {"geodetic_mas_per_yr": measured["geodetic_sigma"]},
            "meta": {"orbit_radius_recovered_m": radius, "orbit_radius_from_stated_altitude_m": nominal_radius,
                     "first_order_gr_at_stated_altitude_mas_per_yr": shared.geodetic_first_order_rad_s(shared.GM_EARTH, nominal_radius) / mas_per_yr,
                     "team_gr_prediction_mas_per_yr": abs(predicted["geodetic_mas_per_yr"])},
        },
        {
            "id": "gpb-frame-dragging",
            "inputs": {"gm_m3_s2": shared.GM_EARTH, "orbit_radius_m": radius,
                       "gyro_declination_deg": will["guide_star_declination_deg"],
                       "spin_angular_momentum_per_mass_m2_s": spin_per_mass},
            "targets": {"frame_dragging_mas_per_yr": abs(measured["frame_dragging_mas_per_yr"])},
            "sigma": {"frame_dragging_mas_per_yr": measured["frame_dragging_sigma"]},
            "meta": {"spin_per_mass_recovered_m2_s": spin_per_mass, "team_gr_prediction_mas_per_yr": abs(predicted["frame_dragging_mas_per_yr"])},
        },
        {
            "id": "earth-moon-de-sitter",
            "inputs": {"gm_m3_s2": shared.GM_SUN, "orbit_radius_m": shared.AU},
            # Williams et al. (2004): K_gp is the relative deviation of the geodetic precession from general relativity.
            "targets": {"geodetic_mas_per_yr": de_sitter * (1.0 + llr["geodetic_precession_kgp"])},
            "sigma": {"geodetic_mas_per_yr": de_sitter * llr["geodetic_precession_kgp_sigma"]},
            "meta": {"kgp": llr["geodetic_precession_kgp"], "first_order_formula_mas_per_yr": de_sitter},
        },
    ]
    return {"cases": cases}
