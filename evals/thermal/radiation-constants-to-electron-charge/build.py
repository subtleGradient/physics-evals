"""Planck's determination of the elementary charge from the two constants of black-body radiation.

One case.  Inputs, all as printed in Planck's Theory of Heat Radiation (1913):
  - the Stefan-Boltzmann constant: the mean of the two experiments Planck reports, each at its last
    printed value (Kurlbaum 1898 as corrected in 1912, given as the density constant a and turned into
    sigma = a c / 4 with Planck's c; Westphal 1912, final value);
  - the displacement constant b = lambda_max T: the mean of Lummer and Pringsheim's and Paschen's;
  - the gas constant per mol and the charge of a gram-equivalent (Faraday), as Planck uses them.
Target: Millikan's oil-drop value of the elementary charge with his error (The Electron, 1924).

Error of the comparison (README): Millikan's error, and the error of each radiation constant taken as
half the difference of the two experiments (the standard error of a mean of two), carried to the charge
by d ln e / d ln sigma = 1 and d ln e / d ln b = 3.  Those exponents follow from dimensions for any
theory whose radiation law has the two constants of Planck's and nothing else.
"""
import math

import yaml

NAMES = ("stefan_constant_erg_cm2_s_k4", "wien_displacement_cm_k", "gas_constant_erg_mol_k", "faraday_constant_emu_mol")
# Questions with no measured answer, in the same units.  Round numbers, not data.
OFF_GRID = [(5.0e-5, 0.30, 8.0e7, 1.0e4), (6.0e-5, 0.25, 8.3e7, 9.0e3), (1.0e-4, 0.50, 1.0e8, 2.0e4)]


def typed(ctx, relative):
    spec = yaml.safe_load(ctx.data(relative).read_text(encoding="utf-8"))
    return {entry["id"]: entry["value"] for entry in spec["numbers"]}


def build(ctx):
    planck = typed(ctx, "hist-planck-heat-radiation/radiation_constants.yaml")
    millikan = typed(ctx, "hist-millikan-electron/constants.yaml")
    light = planck["light_speed_cm_s"]
    sigmas = {"Kurlbaum 1898, corrected 1912": planck["a_kurlbaum_corrected"] * light / 4.0,
              "Westphal 1912, final": planck["sigma_westphal_final_erg_cm2_s_k4"]}
    displacements = {"Lummer and Pringsheim": planck["b_lummer_pringsheim_cm_k"], "Paschen": planck["b_paschen_cm_k"]}

    def mean_and_relative_error(values):
        first, second = values
        centre = 0.5 * (first + second)
        return centre, 0.5 * abs(first - second) / centre

    stefan, stefan_relative = mean_and_relative_error(list(sigmas.values()))
    displacement, displacement_relative = mean_and_relative_error(list(displacements.values()))
    charge, charge_sigma = millikan["e_oil_drop_esu"], millikan["e_oil_drop_sigma_esu"]
    terms = {"stefan_constant": stefan_relative, "displacement_constant_cubed": 3.0 * displacement_relative,
             "oil_drop": charge_sigma / charge}
    relative = math.sqrt(sum(term ** 2 for term in terms.values()))
    case = {
        "id": "planck-1913-against-millikan",
        "inputs": dict(zip(NAMES, (stefan, displacement, float(planck["gas_constant_erg_mol_k"]), float(planck["faraday_emu_per_mol"])))),
        "targets": {"elementary_charge_esu": charge},
        "sigma": {"elementary_charge_esu": relative * charge},
        "meta": {"stefan_constants_erg_cm2_s_k4": sigmas, "displacement_constants_cm_k": displacements,
                 "relative_sigma_terms": terms, "relative_sigma": relative,
                 "planck_printed_1913_esu": planck["e_planck_1913_esu"], "planck_printed_1900_esu": planck["e_planck_1900_esu"],
                 "thomson_condensation_esu": planck["e_thomson_condensation_esu"]},
    }
    probes = [{"inputs": dict(zip(NAMES, values)), "n": {"elementary_charge_esu": 1}} for values in OFF_GRID]
    return {"cases": [case], "probe_inputs": probes}
