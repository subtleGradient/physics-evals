"""One case: the same event as dynamics/gw170817-speed, read as a test of whether gravitational waves and light
are delayed alike by the gravitational potential of the Milky Way."""


def build(ctx):
    shared = ctx.pack_module()
    event = shared.load(ctx, "gw170817")
    test = shared.own(ctx, "gw170817_context")["shapiro_delay_test"]
    gm = test["milky_way_mass_msun"] * shared.GM_SUN
    inner_kpc, distance_mpc = float(test["inner_radius_kpc"]), float(event["distance_used_mpc"])
    lags = event["emission_lag_assumed_s"]
    lo, hi = (lag - event["arrival_delay_s"] for lag in lags)         # travel time of the wave minus that of the light, seconds
    centre, sigma = shared.box_as_gaussian(lo, hi, event["arrival_delay_sigma_s"])
    unit = shared.keplerian_delay_per_unit_coupling_s(gm, inner_kpc * 1.0e3 * shared.PC, distance_mpc * shared.MPC)
    return {"cases": [{
        "id": "gw170817-milky-way",
        "inputs": {"gm_m3_s2": gm, "inner_radius_kpc": inner_kpc, "distance_mpc": distance_mpc},
        "targets": {"gw_minus_light_delay_s": centre},
        "sigma": {"gw_minus_light_delay_s": sigma},
        "meta": {"window_s": [lo, hi], "delay_per_unit_coupling_s": unit, "relativistic_delay_of_either_signal_s": 2.0 * unit,
                 "gamma_difference_window": [lo / unit, hi / unit],
                 "published_gamma_difference_window": test["gamma_gw_minus_gamma_em"]},
    }]}
