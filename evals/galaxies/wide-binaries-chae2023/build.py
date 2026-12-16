"""One case: the main sample of Chae 2023 (26,615 binaries within 200 pc), two bins of Newtonian acceleration."""
import math

import yaml


def build(ctx):
    data = yaml.safe_load(ctx.data("wide-binaries/chae2023.yaml").read_text())
    bins = data["bins"]
    factor = math.sqrt(2.0)      # Eq. 22 of the paper: g_obs / g_pred = 10^(sqrt(2) delta)
    external = data["external_field_m_s2"]
    case = {
        "id": "chae2023-main-sample",
        "inputs": {"internal_newtonian_acceleration_m_s2": [10.0 ** row["log10_g_newton_m_s2"] for row in bins],
                   "external_field_m_s2": external},
        "targets": {"log10_acceleration_ratio": [factor * row["delta"] for row in bins]},
        "sigma": {"log10_acceleration_ratio": [factor * row["delta_sigma"] for row in bins]},
        "meta": {"sample": data["main_sample"], "points": len(bins), "delta": [row["delta"] for row in bins]},
    }
    # Unscored: accelerations nobody has binned, same external field.
    probes = [{"inputs": {"internal_newtonian_acceleration_m_s2": [value], "external_field_m_s2": external},
               "n": {"log10_acceleration_ratio": 1}} for value in (1e-7, 3e-10, 1e-11)]
    return {"cases": [case], "probe_inputs": probes}
