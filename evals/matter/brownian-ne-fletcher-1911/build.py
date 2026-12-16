"""One case: N e from the Brownian movement of nine charged oil drops (Fletcher 1911), against electrolysis.

Target: the square of the mean of sqrt(N e) weighted by the number of displacements, as in the source.
Sigma: twice the fractional standard error of that weighted mean, from the weighted scatter of the
nine values (factor 9/8 for the estimated mean).  Fixed before any theory was run (see eval.yaml).
"""
import math

import yaml


def build(ctx):
    data = yaml.safe_load(ctx.data("millikan-the-electron/brownian_ne.yaml").read_text(encoding="utf-8"))
    values = [row[0] * 1.0e7 for row in data["table"]]
    weights = [float(row[1]) for row in data["table"]]
    total = sum(weights)
    mean = sum(w * v for w, v in zip(weights, values)) / total
    count = len(values)
    variance = sum(w * (v - mean) ** 2 for w, v in zip(weights, values)) / total * count / (count - 1)
    standard_error = math.sqrt(variance * sum(w * w for w in weights)) / total
    target = mean ** 2
    fraction = 2.0 * standard_error / mean
    case = {
        "id": "nine-drops-in-air",
        "inputs": {"electrolysis_charge_per_equivalent_esu": float(data["electrolysis_value_esu"]["first_edition_1917"])},
        "targets": {"ne_brownian_esu": target},
        "sigma": {"ne_brownian_esu": fraction * target},
        "meta": {"weighted_mean_sqrt_ne": mean, "printed_weighted_mean_sqrt_ne": data["weighted_mean_printed"]["sqrt_ne_1e7"] * 1.0e7,
                 "sigma_fraction": fraction, "displacements": total,
                 "electrolysis_second_edition_esu": data["electrolysis_value_esu"]["second_edition_1924"]},
    }
    # Off-grid, asked and not scored: worlds in which a gram-equivalent carries another charge.
    probes = [{"inputs": {"electrolysis_charge_per_equivalent_esu": v}, "n": {"ne_brownian_esu": 1}} for v in (1.0e14, 9.0e14)]
    return {"cases": [case], "probe_inputs": probes}
