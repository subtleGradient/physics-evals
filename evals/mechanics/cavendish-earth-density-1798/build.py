"""One case: the mean density of the Earth from Cavendish's torsion balance, 1798.

Target: the mean of the 29 densities of his concluding table (5.448; he prints 5.48, which is the mean
for his second wire only).  Error (fixed before any theory was run, see README): the standard error of
the mean of the 17 experiments, each experiment entering with the mean of its own results.

The inputs are the two numbers Cavendish himself took from outside the experiment (the length of the
seconds pendulum and the diameter of the Earth), converted to metres with the present definitions of
the inch and the foot, and the density of water, which is his unit.
"""
import statistics

import yaml

INCH_M = 0.0254
FOOT_M = 0.3048
WATER_KG_M3 = 1000.0


def build(ctx):
    data = yaml.safe_load(ctx.data("tabletop-originals/cavendish1798.yaml").read_text(encoding="utf-8"))
    table = data["conclusion_table"]
    every = [value for values in table.values() for value in values]
    per_experiment = [statistics.mean(values) for values in table.values()]
    target = statistics.mean(every)
    sigma = statistics.stdev(per_experiment) / len(per_experiment) ** 0.5
    used = data["constants_used_by_cavendish"]
    inputs = {
        "seconds_pendulum_length_m": round(used["seconds_pendulum_length_inches"] * INCH_M, 6),
        "body_mean_diameter_m": used["earth_mean_diameter_feet"] * FOOT_M,
        "water_density_kg_m3": WATER_KG_M3,
    }
    case = {
        "id": "earth-29-results",
        "inputs": inputs,
        "targets": {"mean_density_over_water": target},
        "sigma": {"mean_density_over_water": sigma},
        "meta": {"printed_result": data["printed_result"]["density"], "results": len(every), "experiments": len(per_experiment),
                 "scatter_of_single_results": statistics.stdev(every),
                 "mean_first_wire": statistics.mean(table[1] + table[2] + table[3]),
                 "cavendish_bound_fraction": data["printed_result"]["bound_fraction"]},
    }
    probe = {"inputs": {"seconds_pendulum_length_m": 0.162, "body_mean_diameter_m": 3.4748e6, "water_density_kg_m3": WATER_KG_M3}}
    return {"cases": [case], "probe_inputs": [probe]}
