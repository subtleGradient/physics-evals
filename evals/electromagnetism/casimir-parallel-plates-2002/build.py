"""One case: the Casimir force coefficient between parallel chromium plates (Bressi et al. 2002), plus two
questions with no measured answer (asked, not scored)."""
import yaml


def build(ctx):
    data = yaml.safe_load(ctx.data("casimir-bressi-2002/bressi2002.yaml").read_text(encoding="utf-8"))
    k = data["force_coefficient_n_m2"]
    lo, hi = data["fit_gap_range_m"]["value"]
    case = {
        "id": "chromium-plates-0.5-1.1um",
        "inputs": {"geometry": "parallel plates", "material": "chromium", "gap_min_m": lo, "gap_max_m": hi,
                   "temperature_k": float(data["temperature_k"]["value"])},
        "targets": {"force_coefficient_n_m2": k["value"]},
        "sigma": {"force_coefficient_n_m2": k["sigma"]},
        "meta": {"printed_ideal_conductor_value": data["printed_theory_n_m2"]["value"],
                 "alternative_fit": [data["force_coefficient_alternative_fit_n_m2"]["value"],
                                     data["force_coefficient_alternative_fit_n_m2"]["sigma"]],
                 "free_exponent_of_frequency_shift": data["distance_exponent_free_fit"]["value"]},
    }
    probes = [
        {"inputs": {"geometry": "parallel plates", "material": "gold", "gap_min_m": 0.5e-6, "gap_max_m": 1.1e-6,
                    "temperature_k": 4.0}, "n": {"force_coefficient_n_m2": 1}},
        {"inputs": {"geometry": "parallel plates", "material": "chromium", "gap_min_m": 1.0e-6, "gap_max_m": 3.0e-6,
                    "temperature_k": 300.0}, "n": {"force_coefficient_n_m2": 1}},
    ]
    return {"cases": [case], "probe_inputs": probes}
