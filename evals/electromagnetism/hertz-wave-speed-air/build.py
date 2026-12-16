"""One case: the delay of electromagnetic action through air, from Hertz's 1888 interference experiment.

Target: the given distance over Hertz's 320,000 km/s.  Sigma: a quarter of the interval between the
delays at his two printed bounds (1.5 times and 2/3 of that speed), i.e. the bounds read as two
standard deviations.  Fixed before any theory was run (see eval.yaml).
"""
import yaml


def build(ctx):
    data = yaml.safe_load(ctx.data("hertz-electric-waves/finite_velocity.yaml").read_text(encoding="utf-8"))
    distance = float(data["interference_reversal_distance_m"])
    speed = data["velocity_in_air_km_s"] * 1.0e3
    low_speed = speed * data["lower_bound_factor"][0] / data["lower_bound_factor"][1]
    high_speed = speed * data["upper_bound_factor"]
    target = distance / speed
    sigma = (distance / low_speed - distance / high_speed) / 4.0
    case = {
        "id": "air-7.5-m",
        "inputs": {"medium": "air", "distance_m": distance},
        "targets": {"arrival_delay_s": target},
        "sigma": {"arrival_delay_s": sigma},
        "meta": {"speed_printed_km_s": data["velocity_in_air_km_s"], "bounds_km_s": [low_speed / 1.0e3, high_speed / 1.0e3],
                 "sigma_fraction": sigma / target},
    }
    # Off-grid, asked and not scored: other distances.
    probes = [{"inputs": {"medium": "air", "distance_m": d}, "n": {"arrival_delay_s": 1}} for d in (1.0, 15.0, 300.0)]
    return {"cases": [case], "probe_inputs": probes}
