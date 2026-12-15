"""One case: the Cassini conjunction of 2002, as a change of round-trip light time between two impact parameters."""
import math

FAR_OVER_NEAR = 10.0          # our choice of the second geometry: ten times the impact parameter of closest approach
EARTH_DISTANCE_AU = 1.0       # nominal; the review does not give the Earth's distance on the day
# |exact general-relativistic value / first-order formula - 1| for this geometry is 2.4e-6, and the
# isotropic matrix of the Asymmetric Tensor Preprint differs from the formula by 4.3e-6 (pe_geodesics; see the README).
# The target is built from the formula, so that much is not known about it.
TRUNCATION = 3.0e-6

# Questions with no measured answer: (GM / GM_sun, emitter au, reflector au, near in solar radii, far in solar radii)
OFF_GRID = [(1.0, 1.0, 1.5, 3.0, 12.0), (1.0, 1.0, 30.0, 5.0, 6.0), (1.0e-3, 5.0, 6.0, 0.2, 1.0), (10.0, 2.0, 2.0, 4.0, 40.0)]


def build(ctx):
    shared = ctx.pack_module()
    cassini = shared.load(ctx, "will2014")["shapiro_delay"]["cassini_2003"]
    near = cassini["closest_approach_solar_radii"] * shared.R_SUN
    far = FAR_OVER_NEAR * near
    inputs = {
        "gm_m3_s2": shared.GM_SUN,
        "emitter_distance_m": EARTH_DISTANCE_AU * shared.AU,
        "reflector_distance_m": cassini["spacecraft_distance_au"] * shared.AU,
        "impact_parameter_near_m": near,
        "impact_parameter_far_m": far,
    }
    # The published number is gamma; the multiplier of the first-order formula is (1 + gamma)/2.
    unit = shared.shapiro_change_first_order_s(shared.GM_SUN, near, far) * 1e6
    case = {
        "id": "cassini-2002",
        "inputs": inputs,
        "targets": {"delay_change_us": unit * (1.0 + 0.5 * cassini["gamma_minus_1"])},
        "sigma": {"delay_change_us": unit * math.hypot(0.5 * cassini["sigma"], TRUNCATION)},
        "meta": {"gamma_minus_1": cassini["gamma_minus_1"], "sigma_gamma": cassini["sigma"],
                 "first_order_formula_us": unit, "truncation": TRUNCATION},
    }
    probes = [{"inputs": {"gm_m3_s2": scale * shared.GM_SUN, "emitter_distance_m": r1 * shared.AU, "reflector_distance_m": r2 * shared.AU,
                          "impact_parameter_near_m": b1 * shared.R_SUN, "impact_parameter_far_m": b2 * shared.R_SUN},
               "n": {"delay_change_us": 1}} for scale, r1, r2, b1, b2 in OFF_GRID]
    return {"cases": [case], "probe_inputs": probes}
