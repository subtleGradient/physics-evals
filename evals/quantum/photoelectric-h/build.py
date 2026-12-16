"""Stopping potential against frequency: Millikan's sodium (1916), and a photomultiplier with LEDs (Loparco et al. 2016)."""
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


def case(case_id, low_hz, high_hz, slope, sigma_slope, meta):
    span = high_hz - low_hz
    return {"id": case_id,
            "inputs": {"frequency_low_hz": low_hz, "frequency_high_hz": high_hz, "irradiance_w_m2": NOMINAL_IRRADIANCE_W_M2,
                       "measurement": case_id},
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
    for index, row in enumerate(table["rows"], start=1):
        slope = row["slope_1e15"]["value"] * 1.0e-15
        cases.append(case(f"millikan1916-sodium-table2-row{index}", frequency_hz(reference), frequency_hz(row["line_angstrom"]), slope,
                          TABLE_2_SIGMA_FRACTION * slope, {"surface": "sodium", "what": f"line {row['line_angstrom']} A compared with {reference} A"}))
    leds, fit = loparco["leds"], loparco["fit"]
    cases.append(case("loparco2016-sbcs-photomultiplier", leds["red"]["frequency_1e14_hz"]["value"] * 1.0e14,
                      leds["violet"]["frequency_1e14_hz"]["value"] * 1.0e14, fit["slope_volt_per_hz"]["value"],
                      fit["slope_sigma_volt_per_hz"]["value"], {"surface": "Sb-Cs photocathode", "what": "fit to five LEDs, red to violet"}))
    probes = [{"inputs": {"frequency_low_hz": low, "frequency_high_hz": high, "irradiance_w_m2": NOMINAL_IRRADIANCE_W_M2, "measurement": "none (off-grid question)"},
               "n": {"stopping_potential_difference_v": 1}} for low, high in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
