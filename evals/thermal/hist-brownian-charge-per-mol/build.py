"""Brownian movement in gases against electrolysis (Fletcher's nine oil drops of 1911, as printed in Millikan's The Electron, Table XIV).

One case.  Input: the charge that deposits one gram-equivalent in electrolysis, in electrostatic units, as
Millikan prints it beside the result.  Target: the quantity

    (4 / pi) R T (v1 + v2)_0 tau / (F_field (mean |dx|)^2)

measured on single drops, where mean |dx| is the mean Brownian displacement of the drop in the time tau,
(v1 + v2)_0 the change of the same drop's speed per elementary charge in the field F_field, R the gas constant
per mol and T the temperature.  The book prints its square root for each of nine drops with the number n of
displacements used.  The nine are one quantity measured nine times: one case, whose target is their mean
weighted by n (the book's own weights) and whose error is the weighted standard deviation of that mean.

Error model (README, written before any theory was run): the scatter of the nine drops about their weighted
mean, sqrt( sum w (y - mean)^2 / ((k - 1) sum w) ), y the value of one drop and w = n.  The electrolytic value
is taken as exact.
"""
import math

import yaml

NAMES = ("electrolysis_charge_per_mol_esu",)
OFF_GRID = [(1.0e14,), (5.0e14,), (2.0e15,)]          # questions with no measured answer; round numbers, not data
SCALE = 1.0e7                                          # the table's column is sqrt(Ne) in units of 1e7


def typed(ctx, relative):
    spec = yaml.safe_load(ctx.data(relative).read_text(encoding="utf-8"))
    return {entry["id"]: entry["value"] for entry in spec["numbers"]}


def weighted_mean(values, weights):
    total = sum(weights)
    mean = sum(weight * value for weight, value in zip(weights, values)) / total
    scatter = sum(weight * (value - mean) ** 2 for weight, value in zip(weights, values))
    return mean, math.sqrt(scatter / ((len(values) - 1) * total))


def build(ctx):
    book = typed(ctx, "hist2-millikan-electron/brownian.yaml")
    rows = [book[f"drop_{index}"] for index in range(1, 10)]
    roots, counts = [row[0] * SCALE for row in rows], [float(row[1]) for row in rows]
    assert abs(sum(counts) - book["displacements_total"]) < 0.5, "the table's n do not add up to the printed total"
    root_mean, root_error = weighted_mean(roots, counts)
    assert abs(root_mean - book["sqrt_ne_weighted_mean"]) < 0.0006 * SCALE, "the weighted mean is not the printed one"
    products = [root ** 2 for root in roots]
    mean, error = weighted_mean(products, counts)
    case = {
        "id": "fletcher-1911-nine-drops",
        "inputs": {"electrolysis_charge_per_mol_esu": float(book["ne_electrolysis_esu"])},
        "targets": {"brownian_charge_per_mol_esu": mean},
        "sigma": {"brownian_charge_per_mol_esu": error},
        "meta": {"drops": [{"sqrt_ne": root, "displacements": count, "ne": product} for root, count, product in zip(roots, counts, products)],
                 "weighted_mean_sqrt_ne": root_mean, "weighted_error_sqrt_ne": root_error, "relative_sigma": error / mean,
                 "millikan_printed_sqrt_ne": book["sqrt_ne_weighted_mean"], "millikan_printed_ne": book["ne_brownian_esu"],
                 "expected_relative_error_from_counting": 2.0 * math.sqrt(math.pi / 2.0 - 1.0) / math.sqrt(sum(counts))},
    }
    probes = [{"inputs": dict(zip(NAMES, values)), "n": {"brownian_charge_per_mol_esu": 1}} for values in OFF_GRID]
    return {"cases": [case], "probe_inputs": probes}


if __name__ == "__main__":            # python3 build.py prints the case
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from harness.evalspec import BuildContext
    for entry in build(BuildContext(Path(__file__).resolve().parent))["cases"]:
        for name, target in entry["targets"].items():
            print(f"{entry['id']:30s} {name} = {target:.5g} +- {entry['sigma'][name]:.3g}")
        print("  inputs:", entry["inputs"])
        print("  meta:", {key: value for key, value in entry["meta"].items() if key != "drops"})
