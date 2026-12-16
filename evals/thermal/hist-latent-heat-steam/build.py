"""Steam at 100 C: the slope of the vapour-pressure curve from the heat of vaporization (Planck, Treatise on Thermodynamics, sec. 175).

One case, on the existing observable phase.coexistence_slope.  Inputs, all as printed in the book:
  - the temperature, 373 K;
  - the heat of vaporization measured by Regnault with a calorimeter, 536 calories per gram, turned into
    mechanical units with Joule's equivalent of the laboratory calorie as the book prints it (419e5 erg);
  - the volume of a gram of saturated steam minus that of a gram of water: the steam volume is the mean of the
    two determinations the book prints (Wuellner 1658, sec. 175; Hirn 1650.4, sec. 181), the water 1 cm^3.
Target: the rise of the pressure of saturated steam per degree at 100 C measured by Regnault, 27.2 mm of
mercury, in pascal per kelvin with the book's 760 mm = 1013650 dyn/cm^2.

Planck runs the calculation the other way (he computes the heat, 535, and compares it with 536); the relation
is the same and the existing observable asks for the slope.

Error model (README, written before any theory was run): the steam volume carries half the difference of the
two printed determinations; every other printed number carries the rounding of its last printed digit
(uniform, step / sqrt 12); all in quadrature on the slope, each with the first power.
"""
import math

import yaml

NAMES = ("temperature_k", "latent_heat_j_kg", "volume_change_m3_kg")
# Questions with no measured answer.  Round numbers, not data.
OFF_GRID = [(300.0, 2.4e6, 40.0), (450.0, 2.0e6, 0.2), (90.0, 2.0e5, 0.05)]
ERG_PER_GRAM_TO_J_PER_KG = 1.0e-4
CM3_PER_GRAM_TO_M3_PER_KG = 1.0e-3
DYN_PER_CM2_TO_PA = 0.1

def typed(ctx, relative):
    spec = yaml.safe_load(ctx.data(relative).read_text(encoding="utf-8"))
    return {entry["id"]: entry["value"] for entry in spec["numbers"]}


def rounding(step):
    """Standard deviation of a number printed to 'step': uniform over one step."""
    return step / math.sqrt(12.0)


def mean_and_half_difference(first, second):
    return 0.5 * (first + second), 0.5 * abs(first - second)


def build(ctx):
    book = typed(ctx, "hist2-planck-thermodynamics/thermodynamics.yaml")
    temperature = float(book["boiling_temperature_k"])
    heat_cal = float(book["latent_heat_regnault_cal_g"])
    joule = float(book["j_laboratory_calorie_erg"])
    steam, steam_error = mean_and_half_difference(float(book["steam_volume_wullner_cm3_g"]), float(book["steam_volume_hirn_100c_cm3_g"]))
    change = steam - float(book["water_volume_100c_cm3_g"])
    slope_mm = float(book["vapour_pressure_slope_mm_k"])
    slope = slope_mm / float(book["atmosphere_mm"]) * float(book["atmosphere_dyn_cm2"]) * DYN_PER_CM2_TO_PA
    terms = {
        "steam_volume_two_determinations": steam_error / change,
        "slope_printed_to_0.1_mm": rounding(0.1) / slope_mm,
        "heat_printed_to_1_cal": rounding(1.0) / heat_cal,
        "joule_equivalent_printed_to_1e5_erg": rounding(1.0e5) / joule,
        "temperature_printed_to_1_k": rounding(1.0) / temperature,
    }
    relative = math.sqrt(sum(term ** 2 for term in terms.values()))
    case = {
        "id": "water-100c-regnault",
        "inputs": dict(zip(NAMES, (temperature, heat_cal * joule * ERG_PER_GRAM_TO_J_PER_KG, change * CM3_PER_GRAM_TO_M3_PER_KG))),
        "targets": {"vapour_pressure_slope_pa_k": slope},
        "sigma": {"vapour_pressure_slope_pa_k": relative * slope},
        "meta": {"slope_mm_mercury_per_k": slope_mm, "heat_cal_per_gram": heat_cal, "erg_per_calorie_used": joule,
                 "steam_volumes_cm3_g": {"Wuellner (sec. 175)": book["steam_volume_wullner_cm3_g"], "Hirn (sec. 181)": book["steam_volume_hirn_100c_cm3_g"]},
                 "relative_sigma_terms": terms, "relative_sigma": relative,
                 "planck_printed_heat_calculated_cal_g": book["latent_heat_planck_calculated_cal_g"],
                 "erg_per_zero_calorie_not_used": book["j_zero_calorie_erg"]},
    }
    probes = [{"inputs": dict(zip(NAMES, values)), "n": {"vapour_pressure_slope_pa_k": 1}} for values in OFF_GRID]
    return {"cases": [case], "probe_inputs": probes}


if __name__ == "__main__":            # python3 build.py prints the case
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from harness.evalspec import BuildContext
    for entry in build(BuildContext(Path(__file__).resolve().parent))["cases"]:
        for name, target in entry["targets"].items():
            print(f"{entry['id']:30s} {name} = {target:.6g} +- {entry['sigma'][name]:.3g}")
        print("  inputs:", entry["inputs"])
        print("  meta:", entry["meta"])
