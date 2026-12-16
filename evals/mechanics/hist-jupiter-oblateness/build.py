"""The flattening of Jupiter (Principia, Book III, Prop. XIX): Pound's micrometer measurements of 1719.

One case.  Inputs, all as printed in the Principia:
  - the rotation period of Jupiter (9h 56');
  - the period of its outermost satellite (16d 16h 32' 9'', Phaenomenon I);
  - that satellite's distance from the centre of Jupiter in semi-diameters of Jupiter: the mean of the four
    observed values that Newton lists (Borelli, Townly, Cassini by the telescope, Cassini by the eclipses).
Target: (greatest diameter - lesser diameter) / greatest diameter, the mean over the four nights on which
Pound measured both diameters with a micrometer on a 123-foot telescope.

Error model (README, written before any theory was run): the target carries the standard deviation of the four
nights divided by sqrt 4; the satellite's distance carries the standard deviation of the four observers
divided by sqrt 4, and enters the comparison as its cube (the ratio of centrifugal force to gravity at the
planet's equator goes as period^2 / distance^3, and the flattening of a slowly turning fluid body is
proportional to that ratio); in quadrature.
"""
import math

import yaml

NAMES = ("rotation_period_s", "satellite_period_s", "satellite_orbit_radius_in_planet_radii")
# Questions with no measured answer.  Round numbers, not data.
OFF_GRID = [(86164.0, 2360000.0, 60.0), (36000.0, 1400000.0, 20.0), (50000.0, 300000.0, 8.0)]


def typed(ctx, relative):
    spec = yaml.safe_load(ctx.data(relative).read_text(encoding="utf-8"))
    return {entry["id"]: entry["value"] for entry in spec["numbers"]}


def mean_and_error(values):
    """Mean of replicates and the standard deviation of the mean (sample standard deviation over sqrt n)."""
    mean = sum(values) / len(values)
    spread = math.sqrt(sum((value - mean) ** 2 for value in values) / (len(values) - 1))
    return mean, spread / math.sqrt(len(values)), spread


def build(ctx):
    figure = typed(ctx, "hist2-principia/jupiter_figure.yaml")
    book = typed(ctx, "hist-principia/book3.yaml")
    hours, minutes = figure["jupiter_rotation_h_min"]
    rotation = 3600.0 * hours + 60.0 * minutes
    days, hours, minutes, seconds = book["jupiter_period_4"]
    period = 86400.0 * days + 3600.0 * hours + 60.0 * minutes + seconds
    observers = {name: float(book[f"jupiter_distance_{name}"][3]) for name in ("borelli", "townly", "cassini_telescope", "cassini_eclipses")}
    distance, distance_error, distance_spread = mean_and_error(list(observers.values()))
    nights = {name: figure[f"pound_1719_{name}"] for name in ("january_28", "march_6", "march_9", "april_9")}
    flattenings = {name: (row[2] - row[3]) / row[2] for name, row in nights.items()}
    target, target_error, target_spread = mean_and_error(list(flattenings.values()))
    terms = {"pound_four_nights": target_error / target, "satellite_distance_cubed": 3.0 * distance_error / distance}
    relative = math.hypot(*terms.values())
    cassini = 1.0 / (float(figure["cassini_1691_fraction"]) + 1.0)      # greater by a fifteenth of the lesser -> 1/16 of the greater
    greater, lesser = figure["newton_uniform_jupiter_ratio"]
    case = {
        "id": "jupiter-pound-1719",
        "inputs": dict(zip(NAMES, (rotation, period, distance))),
        "targets": {"flattening": target},
        "sigma": {"flattening": relative * target},
        "meta": {"pound_nights": {name: {"greatest": row[2], "lesser": row[3], "flattening": flattenings[name]} for name, row in nights.items()},
                 "pound_standard_deviation": target_spread, "satellite_distances_listed": observers, "satellite_distance_sd": distance_spread,
                 "relative_sigma_terms": terms, "relative_sigma": relative,
                 "centrifugal_over_gravity_at_equator_from_inputs": (period / rotation) ** 2 / distance ** 3,
                 "cassini_1691_flattening_not_in_target": cassini,
                 "newton_printed_uniform_jupiter_flattening": (greater - lesser) / greater},
    }
    probes = [{"inputs": dict(zip(NAMES, values)), "n": {"flattening": 1}} for values in OFF_GRID]
    return {"cases": [case], "probe_inputs": probes}


if __name__ == "__main__":            # python3 build.py prints the case
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from harness.evalspec import BuildContext
    for entry in build(BuildContext(Path(__file__).resolve().parent))["cases"]:
        for name, target in entry["targets"].items():
            print(f"{entry['id']:30s} {name} = {target:.5f} +- {entry['sigma'][name]:.5f}")
        print("  inputs:", entry["inputs"])
        print("  meta:", entry["meta"])
