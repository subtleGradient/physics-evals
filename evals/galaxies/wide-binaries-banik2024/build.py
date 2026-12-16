"""One case: the gravity-law parameter of Banik et al. 2024, as a ratio of accelerations by the paper's Eq. 39."""
import math

import yaml


def build(ctx):
    data = yaml.safe_load(ctx.data("wide-binaries/banik2024.yaml").read_text())
    norm = data["eq39_normalisation"]
    alpha = data["alpha_grav"]
    alpha_sigma = 0.5 * (data["alpha_grav_plus"] + data["alpha_grav_minus"])
    root_eta = 1.0 + norm * alpha                      # Eq. 39: alpha_grav = (sqrt(eta) - 1) / 0.193
    target = 2.0 * math.log10(root_eta)
    sigma = 2.0 * norm * alpha_sigma / (root_eta * math.log(10.0))
    external = data["external_field_in_a0"] * data["a0_m_s2_of_the_paper"]
    case = {
        "id": "banik2024-nominal",
        "inputs": {"internal_newtonian_acceleration_m_s2": [external / 100.0], "external_field_m_s2": external},
        "targets": {"log10_acceleration_ratio": [target]},
        "sigma": {"log10_acceleration_ratio": [sigma]},
        "meta": {"alpha_grav": alpha, "alpha_grav_sigma": alpha_sigma, "points": 1},
    }
    probes = [{"inputs": {"internal_newtonian_acceleration_m_s2": [external / ratio], "external_field_m_s2": external},
               "n": {"log10_acceleration_ratio": 1}} for ratio in (0.01, 1.0, 1000.0)]
    return {"cases": [case], "probe_inputs": probes}
