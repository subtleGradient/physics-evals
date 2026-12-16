#!/usr/bin/env python3
"""Numbers for the README of matter/kramers-kronig; run by hand, never by the harness.

    python3 evals/matter/kramers-kronig/diagnostics.py

Calls the status quo's Kramers-Kronig code directly on the cases of the eval and prints, per family:
chi-squared per point under the eval's error model and under half and twice its modulus fraction;
the same with the measured absorption replaced by zero (the three-term smooth series through the anchors
alone), which shows what the absorption adds; and the residuals as a fraction of the modulus.
"""
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT), str(ROOT / "sdk" / "python"), str(ROOT / "theories" / "status-quo" / "modules")]

from harness import evalspec          # noqa: E402
import materials                      # noqa: E402

FAMILIES = {"metals (Johnson and Christy)": ["Ag", "Au", "Cu", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Pd"],
            "semiconductors (Aspnes and Studna)": ["Si", "Ge", "GaP", "GaAs", "GaSb", "InP", "InAs", "InSb"]}


def main():
    evaluation = evalspec.load("matter/kramers-kronig")
    optical = evalspec.BuildContext(evaluation.directory).pack_module("_optical")
    rows = {}
    for case in evaluation.cases:
        inputs = case["inputs"]
        wavelength = np.array(inputs["wavelength_um"])
        k = np.array(inputs["extinction_coefficient"])
        targets = np.array(inputs["target_wavelength_um"])
        measured = np.array(case["targets"]["refractive_index"])
        k_at = np.array([k[list(wavelength).index(w)] for w in targets])
        modulus = np.hypot(measured, k_at)
        table, _, _ = optical.read_nk(evalspec.BuildContext(evaluation.directory), case["meta"]["file"])
        rounding = np.array([optical.rounding_sigma(row[1]) for row in table if float(row[0]) in set(targets)])
        args = (1.0 / wavelength, k, 1.0 / np.array(inputs["anchor_wavelength_um"]), inputs["anchor_refractive_index"], 1.0 / targets)
        predicted, spread = materials.index_from_absorption(*args)
        blind, _ = materials.index_from_absorption(args[0], np.zeros_like(k), *args[2:])
        rows[case["id"]] = dict(residual=predicted - measured, blind=blind - measured, modulus=modulus, rounding=rounding,
                                spread=spread, n=measured, points=len(measured))
    print(f"{'':38s} points  chi2/n at f=1%   2%    4%   | k set to zero, 2% | rms residual/modulus | median own sigma/modulus | with own sigma, 2%")
    for family, members in list(FAMILIES.items()) + [("all", sum(FAMILIES.values(), []))] + [(name, [name]) for name in sum(FAMILIES.values(), [])]:
        cat = {key: np.concatenate([rows[m][key] for m in members]) for key in ("residual", "blind", "modulus", "rounding", "spread")}
        chi = {f: float(np.mean(cat["residual"] ** 2 / ((f * cat["modulus"]) ** 2 + cat["rounding"] ** 2))) for f in (0.01, 0.02, 0.04)}
        blind = float(np.mean(cat["blind"] ** 2 / ((0.02 * cat["modulus"]) ** 2 + cat["rounding"] ** 2)))
        own = float(np.mean(cat["residual"] ** 2 / ((0.02 * cat["modulus"]) ** 2 + cat["rounding"] ** 2 + cat["spread"] ** 2)))
        print(f"{family:38s} {len(cat['residual']):5d}   {chi[0.01]:8.2f} {chi[0.02]:6.2f} {chi[0.04]:6.2f}   | {blind:10.1f}       |"
              f" {100 * math.sqrt(float(np.mean((cat['residual'] / cat['modulus']) ** 2))):8.2f} %          |"
              f" {100 * float(np.median(cat['spread'] / cat['modulus'])):8.2f} %               | {own:6.2f}")


if __name__ == "__main__":
    main()
