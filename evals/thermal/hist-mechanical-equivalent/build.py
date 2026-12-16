"""Mayer's mechanical equivalent of heat from the specific heat of air and the velocity of sound, against Joule's (Planck, Treatise on Thermodynamics, sec. 61, 84-89).

One case.  Inputs, all as printed: the specific heat of air at constant pressure measured with a calorimeter
(0.2375 cal per gram per degree), the molecular weight of air (28.8), the gas constant per mol (826e5 erg per
degree, from the density of gases), the velocity of sound in air at 0 C (33280 cm/s) and that temperature
(273).  Target: the work that is equivalent to one calorie, as Joule measured it by friction: 419e5 erg for
the laboratory calorie referred to the gas thermometer (sec. 61).

Error model (README, written before any theory was run): the book prints no error and no second determination
for any of the inputs, so every printed number carries only the rounding of its last printed digit (uniform,
step / sqrt 12), carried to the answer in first order with the exponents written out below.  That is a floor,
not the uncertainty of Regnault's calorimetry or of the velocity of sound: the eval is shown and NOT counted.
"""
import math

import yaml

NAMES = ("specific_heat_constant_pressure_cal_g_k", "molar_mass_g_mol", "gas_constant_erg_mol_k", "sound_speed_cm_s", "temperature_k")
# Questions with no measured answer.  Round numbers, not data.
OFF_GRID = [(3.4, 2.0, 826.0e5, 126000.0, 273.0), (0.22, 32.0, 826.0e5, 31700.0, 273.0), (0.125, 40.0, 826.0e5, 30800.0, 273.0)]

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
    heat, weight = float(book["air_row"][0]), float(book["air_row"][1])
    gas_constant = float(book["gas_constant_erg_mol_k"])
    sound, temperature = float(book["sound_speed_air_0c_cm_s"]), float(book["sound_temperature_k"])
    target = float(book["j_laboratory_calorie_erg"])
    # Exponents of the answer in each input, with g = 1 / (ratio of specific heats - 1) and the ratio as the book
    # prints it from the sound (1.41): the sound enters through that ratio, which is why its weight is large.
    g = 1.0 / (float(book["gamma_from_sound"]) - 1.0)
    terms = {
        "molecular_weight_printed_to_0.1": (1.0 + g) * rounding(0.1) / weight,
        "gas_constant_printed_to_1e5": (1.0 + g) * rounding(1.0e5) / gas_constant,
        "temperature_printed_to_1_k": g * rounding(1.0) / temperature,
        "sound_speed_printed_to_10_cm_s": 2.0 * g * rounding(10.0) / sound,
        "specific_heat_printed_to_0.0001": rounding(0.0001) / heat,
        "target_printed_to_1e5_erg": rounding(1.0e5) / target,
    }
    relative = math.sqrt(sum(term ** 2 for term in terms.values()))
    case = {
        "id": "air-sound-against-joule",
        "inputs": dict(zip(NAMES, (heat, weight, gas_constant, sound, temperature))),
        "targets": {"erg_per_calorie": target},
        "sigma": {"erg_per_calorie": relative * target},
        "meta": {"joule_height_m": book["joule_height_m"], "erg_per_zero_calorie_not_used": book["j_zero_calorie_erg"],
                 "relative_sigma_terms": terms, "relative_sigma": relative, "exponent_g": g,
                 "planck_printed_ratio_from_sound": book["gamma_from_sound"], "planck_printed_ratio_from_joule": book["air_row"][4]},
    }
    probes = [{"inputs": dict(zip(NAMES, values)), "n": {"erg_per_calorie": 1}} for values in OFF_GRID]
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
