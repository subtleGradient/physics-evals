"""The specific heat of steam at 100 C from quantities measured on the boiling curve (Planck, Treatise on Thermodynamics, sec. 181).

One case.  Inputs, all as printed: the temperature (373 K); the heat of vaporization (536 cal/g) and its fall
with temperature (-0.708 cal/g per degree), both Regnault's; the specific heat of the liquid at 100 C (1.03);
the volume of a gram of saturated steam (mean of Wuellner's 1658 and Hirn's 1650.4 cm^3) and of water (1.0);
the expansion of steam at constant pressure, from Hirn's two volumes (1650.4 at 100 C, 1740 at 118.5 C), and
of the liquid (0.001).  Target: the specific heat of steam at atmospheric pressure measured directly by
Regnault, 0.48 cal per gram per degree.

Error model (README, written before any theory was run): the steam volume carries half the difference of the
two printed determinations; every other printed number the rounding of its last printed digit (uniform,
step / sqrt 12), and 1740 is read as printed to the ten, the cautious reading.  Carried to the specific heat
in first order with the coefficients written out below (they are those of the relation under test, see
theory_laden), in quadrature with the rounding of the target.
"""
import math

import yaml

NAMES = ("temperature_k", "latent_heat_cal_g", "latent_heat_slope_cal_g_k", "liquid_specific_heat_cal_g_k",
         "vapour_volume_cm3_g", "liquid_volume_cm3_g", "vapour_expansion_cm3_g_k", "liquid_expansion_cm3_g_k")
# Questions with no measured answer.  Round numbers, not data.
OFF_GRID = [(350.0, 560.0, -0.65, 1.0, 3400.0, 1.0, 10.0, 0.001), (400.0, 520.0, -0.75, 1.05, 700.0, 1.1, 2.0, 0.001),
            (240.0, 90.0, -0.2, 0.5, 400.0, 1.5, 1.8, 0.002)]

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
    heat = float(book["latent_heat_sec181_cal_g"])
    heat_slope = float(book["latent_heat_slope_cal_g_k"])
    liquid_heat = float(book["liquid_specific_heat_100c"])
    steam, steam_error = mean_and_half_difference(float(book["steam_volume_wullner_cm3_g"]), float(book["steam_volume_hirn_100c_cm3_g"]))
    liquid = float(book["liquid_volume_sec181_cm3_g"])
    low, high = float(book["steam_volume_hirn_100c_cm3_g"]), float(book["steam_volume_hirn_118c_cm3_g"])
    interval = float(book["hirn_second_temperature_c"]) - 100.0
    expansion = (high - low) / interval
    liquid_expansion = float(book["liquid_expansion_cm3_g_k"])
    target = float(book["steam_specific_heat_regnault"])
    # First-order terms on the specific heat of the vapour, cal/g/K.  The coefficient of the vapour's expansion
    # is heat / (volume change): the only large one.  Written out, not computed by a theory.
    per_expansion = heat / (steam - liquid)
    expansion_error = math.hypot(rounding(10.0), rounding(0.1)) / interval
    expansion_error = math.hypot(expansion_error, expansion * rounding(0.1) / interval)
    terms = {
        "expansion_of_steam_from_hirn_1740_read_to_the_ten": per_expansion * expansion_error,
        "steam_volume_two_determinations": per_expansion * (expansion - liquid_expansion) * steam_error / (steam - liquid),
        "heat_of_vaporization_printed_to_1_cal": abs((expansion - liquid_expansion) / (steam - liquid) - 1.0 / temperature) * rounding(1.0),
        "slope_of_heat_printed_to_0.001": rounding(0.001),
        "liquid_specific_heat_printed_to_0.01": rounding(0.01),
        "liquid_expansion_printed_to_0.001": per_expansion * rounding(0.001),
        "temperature_printed_to_1_k": heat / temperature ** 2 * rounding(1.0),
        "target_printed_to_0.01": rounding(0.01),
    }
    sigma = math.sqrt(sum(term ** 2 for term in terms.values()))
    case = {
        "id": "steam-100c-regnault",
        "inputs": dict(zip(NAMES, (temperature, heat, heat_slope, liquid_heat, steam, liquid, expansion, liquid_expansion))),
        "targets": {"vapour_specific_heat_cal_g_k": target},
        "sigma": {"vapour_specific_heat_cal_g_k": sigma},
        "meta": {"steam_volumes_cm3_g": {"Wuellner (sec. 175)": book["steam_volume_wullner_cm3_g"], "Hirn (sec. 181)": low},
                 "hirn_volumes_cm3_g": {"100 C": low, "118.5 C": high}, "sigma_terms": terms,
                 "planck_printed_difference": book["specific_heat_difference_planck"], "planck_printed_result": book["steam_specific_heat_planck"],
                 "perfect_gas_shortcut_printed": book["steam_specific_heat_perfect_gas_shortcut"]},
    }
    probes = [{"inputs": dict(zip(NAMES, values)), "n": {"vapour_specific_heat_cal_g_k": 1}} for values in OFF_GRID]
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
