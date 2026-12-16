"""Stopping potential against frequency: Millikan's sodium (1916), and a photomultiplier with LEDs (Loparco et al. 2016).

One case per distinct question, that is, per pair of frequencies on a surface.  The nine rows of Millikan's
Table II use four pairs of lines (3126 A four times, 3650 A twice, 4047 A twice, 2535 A once, each against
5461 A); the rows of one pair are one case, their weighted mean with its error scaled by sqrt(chi2/dof) when
that exceeds 1.  Until the review of session 3 they were nine cases told apart by a label input; see README.md,
"What changed".
"""
import math
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from harness.constants import CONSTANTS  # noqa: E402

C = CONSTANTS["c"][0]                 # turns the printed wave-lengths into frequencies
ANGSTROM = 1.0e-10
NOMINAL_IRRADIANCE_W_M2 = 1.0         # stipulated by the eval, see theory_laden; no source prints an irradiance
TABLE_2_SIGMA_FRACTION = 0.04         # the upper end of Millikan's "from 1 per cent to 4 per cent", for every row
OFF_GRID = [(4.0e14, 8.0e14), (5.0e14, 5.5e14), (1.0e15, 3.0e15), (6.0e14, 1.2e15)]


def frequency_hz(line_angstrom):
    return C / (line_angstrom * ANGSTROM)


def combine(values, sigmas):
    """Weighted mean of repeated measurements of one quantity -> (mean, error, chi2 about the mean, dof, scale).
    The error is 1/sqrt(sum of weights) times scale = max(1, sqrt(chi2/dof))."""
    weights = [1.0 / sigma ** 2 for sigma in sigmas]
    mean = sum(weight * value for weight, value in zip(weights, values)) / sum(weights)
    chi2 = sum(((value - mean) / sigma) ** 2 for value, sigma in zip(values, sigmas))
    dof = len(values) - 1
    scale = max(1.0, math.sqrt(chi2 / dof)) if dof > 0 else 1.0
    return mean, scale / math.sqrt(sum(weights)), chi2, dof, scale


def case(case_id, low_hz, high_hz, slope, sigma_slope, meta):
    span = high_hz - low_hz
    return {"id": case_id,
            "inputs": {"frequency_low_hz": low_hz, "frequency_high_hz": high_hz, "irradiance_w_m2": NOMINAL_IRRADIANCE_W_M2},
            "targets": {"stopping_potential_difference_v": slope * span},
            "sigma": {"stopping_potential_difference_v": sigma_slope * span},
            "meta": dict(meta, slope_volt_per_hz=slope, slope_sigma_volt_per_hz=sigma_slope)}


def build(ctx):
    millikan = yaml.safe_load(ctx.data("quantum-lab/millikan1916.yaml").read_text(encoding="utf-8"))
    loparco = yaml.safe_load(ctx.data("quantum-lab/loparco2016.yaml").read_text(encoding="utf-8"))
    figure, table = millikan["sodium_figure_5"], millikan["sodium_table_2"]
    lines = figure["lines_angstrom"]["value"]
    slope = figure["slope_volt_per_hz"]["value"]
    cases = [case("millikan1916-sodium-fig5", frequency_hz(max(lines)), frequency_hz(min(lines)), slope,
                  figure["slope_max_uncertainty_fraction"]["value"] * slope,
                  {"surface": "sodium", "what": "slope of the line through five mercury lines; Millikan's 'maximum uncertainty' of 0.5 per cent taken as one sigma"})]
    reference = table["reference_line_angstrom"]["value"]
    by_line = {}                      # the rows of Table II grouped by the line compared with the reference, in order of first appearance
    for row in table["rows"]:
        by_line.setdefault(row["line_angstrom"], []).append(row["slope_1e15"])
    for line, printed in by_line.items():
        slopes = [entry["value"] * 1.0e-15 for entry in printed]
        slope, sigma, chi2, dof, scale = combine(slopes, [TABLE_2_SIGMA_FRACTION * value for value in slopes])
        cases.append(case(f"millikan1916-sodium-table2-{line}A", frequency_hz(reference), frequency_hz(line), slope, sigma,
                          {"surface": "sodium", "what": f"line {line} A compared with {reference} A: weighted mean of {len(slopes)} row(s) of Table II, "
                                                        f"each with 4 per cent, error scaled by sqrt(chi2/dof) if above 1",
                           "rows_printed": [entry["printed"] for entry in printed], "rows_slope_1e15": [entry["value"] for entry in printed],
                           "chi2_about_mean": chi2, "dof": dof, "error_scale": scale}))
    leds, fit = loparco["leds"], loparco["fit"]
    cases.append(case("loparco2016-sbcs-photomultiplier", leds["red"]["frequency_1e14_hz"]["value"] * 1.0e14,
                      leds["violet"]["frequency_1e14_hz"]["value"] * 1.0e14, fit["slope_volt_per_hz"]["value"],
                      fit["slope_sigma_volt_per_hz"]["value"], {"surface": "Sb-Cs photocathode", "what": "fit to five LEDs, red to violet"}))
    probes = [{"inputs": {"frequency_low_hz": low, "frequency_high_hz": high, "irradiance_w_m2": NOMINAL_IRRADIANCE_W_M2},
               "n": {"stopping_potential_difference_v": 1}} for low, high in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}


if __name__ == "__main__":            # python3 build.py prints the cases
    from harness.evalspec import BuildContext
    for entry in build(BuildContext(Path(__file__).resolve().parent))["cases"]:
        meta = entry["meta"]
        print(f"{entry['id']:36s} slope {meta['slope_volt_per_hz'] * 1e15:.4f} +- {meta['slope_sigma_volt_per_hz'] * 1e15:.4f} e-15 V/Hz   "
              f"target {entry['targets']['stopping_potential_difference_v']:.4f} +- {entry['sigma']['stopping_potential_difference_v']:.4f} V   "
              + (f"chi2 {meta['chi2_about_mean']:.2f} for {meta['dof']}" if "dof" in meta else ""))
