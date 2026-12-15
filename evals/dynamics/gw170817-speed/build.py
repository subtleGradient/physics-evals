"""One case: the binary neutron star merger GW170817 and the gamma-ray burst GRB 170817A."""


def build(ctx):
    shared = ctx.pack_module()
    event = shared.load(ctx, "gw170817")
    band = shared.own(ctx, "will2014_dynamics")["ground_based_interferometers"]
    distance = float(event["distance_used_mpc"])
    lo, hi = shared.slowness_window(event["arrival_delay_s"], event["emission_lag_assumed_s"], distance)
    light_time = distance * shared.MPC / shared.C
    centre, sigma = shared.box_as_gaussian(lo, hi, event["arrival_delay_sigma_s"] / light_time)
    exotic = shared.slowness_window(event["arrival_delay_s"], event["exotic_emission_window_s"], distance)
    published = event["speed_difference_fraction"]
    return {"cases": [{
        "id": "gw170817-grb170817a",
        "inputs": {"frequency_hz": float(band["most_sensitive_hz"]), "distance_mpc": distance},
        "targets": {"c_over_vgw_minus_1": centre},
        "sigma": {"c_over_vgw_minus_1": sigma},
        "meta": {
            "window": [lo, hi],
            "published_window_as_slowness": [-published["upper"], -published["lower"]],
            "window_with_exotic_emission_lags": exotic,
            "light_travel_time_s": light_time,
            "z_of_equal_speeds": (0.0 - centre) / sigma,
        },
    }]}
