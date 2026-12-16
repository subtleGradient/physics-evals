"""The quantised Hall resistance of the first plateau: nine laboratory values (von Klitzing's Table 1) combined into one case.

One case per distinct question.  All nine rows of the table answer the same question (plateau 1), so they are
one case: their weighted mean, with its error scaled by sqrt(chi2/dof) because the nine scatter a little more
than their printed errors allow.  Until the review of session 3 they were nine cases told apart by a label
input; see README.md, "What changed".
"""
import math

import yaml

OFF_GRID = [2, 3, 4, 6, 8]            # plateaus that exist; no absolute value for them is printed in the sources


def combine(values, sigmas):
    """Weighted mean of repeated measurements of one quantity -> (mean, error, chi2 about the mean, dof, scale).
    The error is 1/sqrt(sum of weights) times scale = max(1, sqrt(chi2/dof))."""
    weights = [1.0 / sigma ** 2 for sigma in sigmas]
    mean = sum(weight * value for weight, value in zip(weights, values)) / sum(weights)
    chi2 = sum(((value - mean) / sigma) ** 2 for value, sigma in zip(values, sigmas))
    dof = len(values) - 1
    scale = max(1.0, math.sqrt(chi2 / dof)) if dof > 0 else 1.0
    return mean, scale / math.sqrt(sum(weights)), chi2, dof, scale


def build(ctx):
    table = yaml.safe_load(ctx.data("quantum-lab/quantum_hall.yaml").read_text(encoding="utf-8"))["von_klitzing2011"]
    rows = table["rows"]
    mean, error, chi2, dof, scale = combine([row["ohm"]["value"] for row in rows], [row["sigma_ohm"] for row in rows])
    cases = [{
        "id": "first-plateau",
        "inputs": {"plateau_index": 1.0},
        "targets": {"hall_resistance_ohm": mean},
        "sigma": {"hall_resistance_ohm": error},
        "meta": {"what": "weighted mean of the nine rows of the table, error scaled by sqrt(chi2/dof)",
                 "measurements": [{"laboratory": row["laboratory"], "printed": row["ohm"]["printed"]} for row in rows],
                 "chi2_about_mean": chi2, "dof": dof, "error_scale": scale},
    }]
    probes = [{"inputs": {"plateau_index": float(index)}, "n": {"hall_resistance_ohm": 1}} for index in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}


if __name__ == "__main__":            # python3 build.py prints the combination
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from harness.evalspec import BuildContext
    case = build(BuildContext(Path(__file__).resolve().parent))["cases"][0]
    print(f"{case['targets']['hall_resistance_ohm']:.4f} +- {case['sigma']['hall_resistance_ohm']:.4f} ohm, "
          f"chi2 {case['meta']['chi2_about_mean']:.2f} for {case['meta']['dof']}, scale {case['meta']['error_scale']:.3f}")
