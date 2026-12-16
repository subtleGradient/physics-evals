"""Gerlach and Stern (1922): the silver beam splits in two, and the deflection is that of one Bohr magneton within 10 per cent.

One case per distinct question.  The two photographs of the second note measure one quantity (the moment that
accounts for the deflection of the repelled beam of silver), so they are one case: the weighted mean of the two
ratios observed/calculated, with the authors' 10 per cent kept on the mean (it is common to both photographs:
one magnet calibration) and scaled by sqrt(chi2/dof) when that exceeds 1.  The count of beams
is the other case.  Until the review of session 3 the photographs were two cases told apart by a label input;
see README.md, "What changed".
"""
import math

import yaml

BEAM_COUNT_SIGMA = 0.25               # ours: an integer read off a photograph; 1 and 3 are each four sigma away
OFF_GRID = [{"orbital_l": 1.0, "spin_s": 0.5, "total_j": 1.5}, {"orbital_l": 1.0, "spin_s": 0.5, "total_j": 0.5},
            {"orbital_l": 0.0, "spin_s": 1.0, "total_j": 1.0}, {"orbital_l": 2.0, "spin_s": 0.5, "total_j": 2.5}]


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
    data = yaml.safe_load(ctx.data("quantum-lab/gerlach_stern1922.yaml").read_text(encoding="utf-8"))
    moment, splitting = data["moment"], data["splitting"]
    # The ground level of silver (one outer electron with no orbital angular momentum) is today's label of the
    # level, taken from Pakvasa's history of the experiment, not a result of Gerlach and Stern; see theory_laden.
    level = data["ground_level_of_silver"]
    GROUND_LEVEL = {"orbital_l": float(level["orbital_l"]["value"]), "spin_s": float(level["spin_s"]["value"]), "total_j": float(level["total_j"])}
    fraction = moment["error_limit_fraction"]["value"]
    ratios = [row["observed_mm"]["value"] / row["calculated_one_bohr_magneton_mm"]["value"] for row in moment["rows"]]
    mean, independent_error, chi2, dof, scale = combine(ratios, [fraction * ratio for ratio in ratios])
    # Both photographs rest on one magnet calibration and the 10 per cent is the authors' limit of error of the
    # method, so it is common to the two and does not average down: the mean keeps 10 per cent (reviewer audit-3,
    # batch 4).  It is still scaled by sqrt(chi2/dof) if the photographs disagree by more than their errors.
    error = fraction * mean * scale
    cases = [{
        "id": "silver-repelled-beam-moment",
        "inputs": dict(GROUND_LEVEL),
        "targets": {"repelled_beam_moment_bohr_magnetons": mean},
        "sigma": {"repelled_beam_moment_bohr_magnetons": error},
        "meta": {"what": "weighted mean of observed over calculated for the photographs of the second note; the authors' 10 per cent "
                         "limit of error is common to both (one magnet calibration) and is kept on the mean, scaled by sqrt(chi2/dof) if above 1",
                 "error_if_independent": independent_error,
                 "photographs": [{"photograph": row["photograph"], "observed_mm": row["observed_mm"]["value"],
                                  "calculated_for_one_bohr_magneton_mm": row["calculated_one_bohr_magneton_mm"]["value"],
                                  "distance_from_edge_mm": row["distance_from_edge_mm"]["value"], "ratio": ratio}
                                 for row, ratio in zip(moment["rows"], ratios)],
                 "chi2_about_mean": chi2, "dof": dof, "error_scale": scale},
    }]
    cases.append({
        "id": "silver-number-of-beams",
        "inputs": dict(GROUND_LEVEL),
        "targets": {"number_of_beams": float(splitting["beams"]["value"])},
        "sigma": {"number_of_beams": BEAM_COUNT_SIGMA},
        "meta": {"printed": splitting["beams"]["printed"], "undeflected_atoms": splitting["undeflected"]["printed"]},
    })
    probes = [{"inputs": dict(level), "n": {"repelled_beam_moment_bohr_magnetons": 1, "number_of_beams": 1}} for level in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}


if __name__ == "__main__":            # python3 build.py prints the cases
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from harness.evalspec import BuildContext
    for entry in build(BuildContext(Path(__file__).resolve().parent))["cases"]:
        for name, target in entry["targets"].items():
            print(f"{entry['id']:30s} {name} = {target:.4f} +- {entry['sigma'][name]:.4f}"
                  + (f"   chi2 {entry['meta']['chi2_about_mean']:.2f} for {entry['meta']['dof']}" if "dof" in entry["meta"] else ""))
