"""One case: the Moon test of Book III, Proposition IV of the Principia.

Inputs are the three numbers Newton uses (60 Earth radii, 27 d 7 h 43 min, 123249600 Paris feet);
the target is the fall in one second that Huygens got from the seconds pendulum at Paris.

Error model (fixed before any theory was run, see eval.yaml): three times the fractional sample
standard deviation of the five lunar distances quoted in the same paragraph.
"""
import statistics

import yaml


def _value(v):
    return float(v) if not isinstance(v, list) else v[0] + v[1] / v[2]


def build(ctx):
    data = yaml.safe_load(ctx.data("principia/moon_test.yaml").read_text(encoding="utf-8"))
    quoted = {k: _value(v) for k, v in data["moon_distance_earth_radii"].items() if k != "tycho_as_printed"}
    scatter = statistics.stdev(quoted.values()) / statistics.mean(quoted.values())
    d, h, m = data["sidereal_month"]
    fall = data["fall_in_one_second_paris"]
    target = fall["feet"] + fall["inches"] / 12.0 + _value(fall["lines"]) / 144.0
    inputs = {
        "orbit_radius_in_body_radii": float(data["assumed_by_newton"]),
        "orbital_period_s": float(d * 86400 + h * 3600 + m * 60),
        "body_circumference_paris_feet": float(data["earth_circumference_paris_feet"]),
    }
    case = {
        "id": "moon-and-paris-pendulum",
        "inputs": inputs,
        "targets": {"fall_in_first_second_paris_feet": target},
        "sigma": {"fall_in_first_second_paris_feet": 3.0 * scatter * target},
        "meta": {"lunar_distances_quoted": quoted, "fractional_scatter_of_distance": scatter,
                 "newton_printed_feet": 15 + 1 / 12.0 + (1 + 4 / 9.0) / 144.0},
    }
    # Off-grid, asked and not scored: a nearer moon with a shorter month, and another planet's size.
    probes = [
        {"inputs": {"orbit_radius_in_body_radii": 30.0, "orbital_period_s": 834000.0, "body_circumference_paris_feet": inputs["body_circumference_paris_feet"]},
         "n": {"fall_in_first_second_paris_feet": 1}},
        {"inputs": {"orbit_radius_in_body_radii": 5.9, "orbital_period_s": 152854.0, "body_circumference_paris_feet": 1.35e9},
         "n": {"fall_in_first_second_paris_feet": 1}},
    ]
    return {"cases": [case], "probe_inputs": probes}
