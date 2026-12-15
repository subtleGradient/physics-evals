"""Two cases: global geodetic VLBI (asked at 90 degrees from the Sun) and the VLBA experiment of 2005 (asked at the limb)."""
import math

# Questions with no measured answer: (GM in units of the Sun's, observer distance in au, elongation in degrees).
OFF_GRID = [(1.0, 1.0, 1.0), (1.0, 1.0, 45.0), (1.0, 1.0, 135.0), (1.0, 5.2, 10.0), (1.0e-3, 4.0, 0.005), (3.0e5, 100.0, 2.0)]


def build(ctx):
    shared = ctx.pack_module()
    measured = shared.load(ctx, "will2014")["light_deflection"]["measurements"]
    limb_deg = math.degrees(math.asin(shared.R_SUN / shared.AU))
    rows = [
        # id, measurement, elongation in degrees, why this geometry
        ("vlbi-global-2009", measured["vlbi_global_2009"], 90.0, "all-sky survey; asked where the deflection 'is still 4 milliarcseconds'"),
        ("vlba-2005-limb", measured["vlba_2009"], limb_deg, "sources a few degrees from the Sun; asked at the limb, as the result is conventionally quoted"),
    ]
    cases = []
    for case_id, result, elongation, why in rows:
        inputs = {"gm_m3_s2": shared.GM_SUN, "observer_distance_m": shared.AU, "elongation_deg": elongation}
        # The published number is gamma; the multiplier of the first-order formula is (1 + gamma)/2.
        unit = shared.deflection_first_order_rad(shared.GM_SUN, shared.AU, math.radians(elongation)) / shared.ARCSEC
        cases.append({
            "id": case_id,
            "inputs": inputs,
            "targets": {"deflection_arcsec": unit * (1.0 + 0.5 * result["gamma_minus_1"])},
            "sigma": {"deflection_arcsec": unit * 0.5 * result["sigma"]},
            "meta": {"gamma_minus_1": result["gamma_minus_1"], "sigma_gamma": result["sigma"],
                     "first_order_formula_arcsec": unit, "geometry": why},
        })
    probes = [{"inputs": {"gm_m3_s2": scale * shared.GM_SUN, "observer_distance_m": distance * shared.AU, "elongation_deg": elongation},
               "n": {"deflection_arcsec": 1}} for scale, distance, elongation in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
