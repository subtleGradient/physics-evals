"""Two cases from the radiation constants printed in Planck's Theory of Heat Radiation (1914).

Case 1: power emitted per square metre by a black body at 373 K minus that at 273 K (Kurlbaum's
configuration).  The four printed determinations of the constant of total radiation are brought to
that configuration; the target is the one the book adopts (Westphal, November 1912) and sigma the
sample standard deviation of the four.

Case 2: wavelength of greatest emission per unit wavelength at a nominal 1000 K, from the two printed
determinations of lambda_max T; target their mean; sigma their sample standard deviation and a 1 %
allowance for the temperature scale, in quadrature (the allowance was added on review, see eval.yaml).

The error model of case 1 was fixed before any theory was run; that of case 2 was widened once, on
review, after one run (see eval.yaml and the README for the verdicts under both).
"""
import math
import statistics

import yaml

NOMINAL_TEMPERATURE_K = 1000.0
TEMPERATURE_SCALE_ALLOWANCE = 0.01    # fraction of the peak constant; an allowance, not a measured number
C_CM_S = 3.0e10      # the value Planck uses on the page to turn a into sigma ("3 x 10^10")


def _sigma_w_m2_k4(entry):
    """The constant of total radiation of one printed determination, W m^-2 K^-4."""
    if "sigma_w_cm2_deg4" in entry:
        return entry["sigma_w_cm2_deg4"] * 1.0e4
    if "sigma_erg_cm2_s_deg4" in entry:
        return entry["sigma_erg_cm2_s_deg4"] * 1.0e-3
    return entry["a_erg_cm3_deg4"] * C_CM_S / 4.0 * 1.0e-3


def build(ctx):
    data = yaml.safe_load(ctx.data("planck-heat-radiation/radiation_constants.yaml").read_text(encoding="utf-8"))
    hot, cold = float(data["temperatures_used_by_planck"]["hot_k"]), float(data["temperatures_used_by_planck"]["cold_k"])
    span = hot ** 4 - cold ** 4
    emission = {}
    for entry in data["stefan_boltzmann"]:
        if "id" not in entry:
            continue
        if "net_emission_100C_minus_0C_w_cm2" in entry:
            emission[entry["id"]] = entry["net_emission_100C_minus_0C_w_cm2"] * 1.0e4     # the direct measurement
        else:
            emission[entry["id"]] = _sigma_w_m2_k4(entry) * span
    peaks = {entry["id"]: entry["b_cm_deg"] * 1.0e-2 / NOMINAL_TEMPERATURE_K for entry in data["displacement_constant"]}
    cases = [
        {
            "id": "total-emission-373K-minus-273K",
            "inputs": {"hot_temperature_k": hot, "cold_temperature_k": cold},
            "targets": {"net_emitted_power_w_m2": emission["westphal_final_nov_1912"]},
            "sigma": {"net_emitted_power_w_m2": statistics.stdev(emission.values())},
            "meta": {"determinations_w_m2": emission, "adopted": "westphal_final_nov_1912"},
        },
        {
            "id": "spectral-peak-1000K",
            "inputs": {"temperature_k": NOMINAL_TEMPERATURE_K},
            "targets": {"peak_wavelength_m": statistics.mean(peaks.values())},
            "sigma": {"peak_wavelength_m": math.hypot(statistics.stdev(peaks.values()),
                                                    TEMPERATURE_SCALE_ALLOWANCE * statistics.mean(peaks.values()))},
            "meta": {"determinations_m": peaks, "scatter_only_sigma_m": statistics.stdev(peaks.values())},
        },
    ]
    # Off-grid, asked and not scored: the Sun's surface and liquid air.
    probes = [
        {"inputs": {"hot_temperature_k": 5800.0, "cold_temperature_k": 0.0}, "n": {"net_emitted_power_w_m2": 1}},
        {"inputs": {"temperature_k": 80.0}, "n": {"peak_wavelength_m": 1}},
    ]
    return {"cases": cases, "probe_inputs": probes}
