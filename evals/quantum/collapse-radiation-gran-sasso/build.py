"""One case, one number: counts in 1000-3800 keV beyond the simulated radionuclide background.

target   measured counts - simulated background counts = 576 - 506
sigma    sqrt(576 + 506): both are Poisson in the paper's own statistics (SI Eqs. 29 and 34).  Nothing else.
input    z2_weighted_sensitivity_s = a / beta.  The paper prints a (expected signal = a / R0^3) for the
         emission rate  dGamma/dE = beta Z^2 / (R0^3 E)  per atom; dividing by
         beta = 2 G e^2 / (3 pi^(3/2) epsilon_0 c^3) leaves what belongs to the apparatus: the sum over
         materials of Z^2 x atoms x live time x integral of (efficiency / E) dE.  A theory in which an atom
         of atomic number Z emits photons at a rate kappa Z^2 / E per unit energy answers kappa x this input.

The published bound on R0 is not used; meta.bound_check_m repeats the paper's last step from the typed counts.
"""
import math
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from harness.constants import CONSTANTS  # noqa: E402


def build(ctx):
    typed = yaml.safe_load(ctx.data("gran-sasso-collapse-radiation/donadi2021.yaml").read_text(encoding="utf-8"))
    g, e, epsilon_0, c = (CONSTANTS[name][0] for name in ("G", "e", "epsilon_0", "c"))
    beta = 2 * g * e ** 2 / (3 * math.pi ** 1.5 * epsilon_0 * c ** 3)                  # m^3 / s
    a = typed["signal_coefficient_m3"]["value"]
    sensitivity = a / beta                                                                # s
    measured = typed["measured_counts"]["value"]
    background = typed["simulated_background_counts"]["value"]
    window = typed["region_of_interest_kev"]
    b_factor = typed["debye_waller_b_angstrom2"]["value"]
    inputs = {"energy_lo_kev": window["lo"], "energy_hi_kev": window["hi"],
              "z2_weighted_sensitivity_s": float(f"{sensitivity:.4g}"),
              "debye_waller_b_angstrom2": b_factor}
    # the paper's last step: a / R0^3 + 508 < 617
    bound = (a / (typed["upper_point_total_counts_95"]["value"] - typed["expected_background_with_offset"]["value"])) ** (1 / 3)
    case = {
        "id": "germanium-1000-3800-kev",
        "inputs": inputs,
        "targets": {"excess_counts": measured - background},
        "sigma": {"excess_counts": math.sqrt(measured + background)},
        "meta": {"measured_counts": measured, "simulated_background_counts": background,
                 "beta_m3_per_s": beta, "signal_coefficient_m3": a,
                 "bound_check_m": bound, "printed_bound_m_not_used": typed["printed_bound_r0_m"]["value"],
                 "target_plus_three_sigma_counts": measured - background + 3 * math.sqrt(measured + background)},
    }
    # Off-grid questions, asked and not scored: a warmer crystal (twice the Debye-Waller factor) and ten
    # times the sensitivity.
    probes = [{"inputs": dict(inputs, debye_waller_b_angstrom2=2 * b_factor)},
              {"inputs": dict(inputs, z2_weighted_sensitivity_s=10 * inputs["z2_weighted_sensitivity_s"])}]
    return {"cases": [case], "probe_inputs": probes}
