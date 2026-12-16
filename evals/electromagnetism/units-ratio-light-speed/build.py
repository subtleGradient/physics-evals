"""One case: the speed of light predicted from each of three electrical determinations of the ratio of units.

Target: the mean of the three optical values of Maxwell's table, repeated for each prediction.
Sigma: the sample standard deviation of the three electrical values (the error of one determination).
Correlated part: the standard error of the optical mean, common to the three predictions.
Fixed before any theory was run (see eval.yaml).
"""
import math
import statistics

import yaml


def build(ctx):
    data = yaml.safe_load(ctx.data("maxwell-treatise/units_ratio_and_light.yaml").read_text(encoding="utf-8"))
    electrical = {k: float(v) for k, v in data["ratio_of_electric_units_m_s"].items()}
    optical = {k: float(v) for k, v in data["velocity_of_light_m_s"].items()}
    optical_mean = statistics.mean(optical.values())
    optical_sem = statistics.stdev(optical.values()) / math.sqrt(len(optical))
    electrical_sd = statistics.stdev(electrical.values())
    n = len(electrical)
    case = {
        "id": "weber-maxwell-thomson",
        "inputs": {"units_ratio_m_s": list(electrical.values())},
        "targets": {"light_speed_m_s": [optical_mean] * n},
        "sigma": {"light_speed_m_s": [electrical_sd] * n},
        "corr_frac": {"light_speed_m_s": optical_sem / optical_mean},
        "meta": {"experimenters": list(electrical), "optical_values_m_s": optical,
                 "electrical_sd_fraction": electrical_sd / statistics.mean(electrical.values()),
                 "optical_sem_fraction": optical_sem / optical_mean},
    }
    # Off-grid, asked and not scored: what the speed of light would be for other values of the ratio.
    probes = [{"inputs": {"units_ratio_m_s": [2.0e8, 4.0e8]}, "n": {"light_speed_m_s": 2}}]
    return {"cases": [case], "probe_inputs": probes}
