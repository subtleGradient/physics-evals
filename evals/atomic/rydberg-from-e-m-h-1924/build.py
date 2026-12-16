"""One case: the Rydberg frequency of hydrogen from e, e/m and h as printed in 1924 (Millikan, The Electron, 2nd ed., p. 214).

Sigma: the published relative accuracies of the three inputs, carried with the powers 5 (e), 3 (h)
and 1 (e/m) of Bohr's formula, in quadrature.  Fixed before any theory was run (see eval.yaml).
"""
import math

import yaml


def _rel(entry):
    numerator, denominator = entry["relative_error"]
    return numerator / denominator


def build(ctx):
    data = yaml.safe_load(ctx.data("millikan-the-electron/rydberg_test.yaml").read_text(encoding="utf-8"))
    e, em, h = data["electron_charge_esu"], data["charge_to_mass_emu_per_g"], data["planck_constant_erg_s"]["duane_x_ray"]
    target = float(data["rydberg_frequency_hydrogen_hz"]["value"])
    fraction = math.sqrt((5 * _rel(e)) ** 2 + (3 * _rel(h)) ** 2 + _rel(em) ** 2)
    inputs = {"electron_charge_esu": float(e["value"]), "charge_to_mass_emu_per_g": float(em["value"]),
              "planck_constant_erg_s": float(h["value"])}
    case = {
        "id": "hydrogen-balmer-constant",
        "inputs": inputs,
        "targets": {"rydberg_frequency_hz": target},
        "sigma": {"rydberg_frequency_hz": fraction * target},
        "meta": {"sigma_fraction": fraction, "millikan_computed_hz": data["millikan_computed"]["value_hz"]},
    }
    # Off-grid, asked and not scored: a world with a different quantum of action, and one with a heavier electron.
    probes = [
        {"inputs": dict(inputs, planck_constant_erg_s=1.3e-26), "n": {"rydberg_frequency_hz": 1}},
        {"inputs": dict(inputs, charge_to_mass_emu_per_g=8.5e4), "n": {"rydberg_frequency_hz": 1}},
    ]
    return {"cases": [case], "probe_inputs": probes}
