#!/usr/bin/env python3
"""Numbers for the README of matter/drude-metals; run by hand, never by the harness.

    python3 evals/matter/drude-metals/diagnostics.py

Calls the free-electron row's code on the cases of the eval and prints, per metal and band, the median
ratio of predicted to tabulated n and k and the chi-squared per number in linear n and k at half, one and
two times the eval's modulus fraction; and the plasma and collision wavenumbers read from the given points.
"""
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT), str(ROOT / "sdk" / "python"), str(ROOT / "theories" / "drude-free-electron" / "modules")]

from harness import evalspec          # noqa: E402
import metals                         # noqa: E402


def main():
    evaluation = evalspec.load("matter/drude-metals")
    print(f"{'case':22s} points  n pred/tab (median)  k pred/tab (median)   chi2 per number at 2.5%     5%      10%")
    totals = {}
    for case in evaluation.cases:
        inputs = case["inputs"]
        answer = metals.metal_index(inputs, None)
        n, k = np.array(answer["refractive_index"]), np.array(answer["extinction_coefficient"])
        tn, tk = np.array(case["targets"]["refractive_index"]), np.array(case["targets"]["extinction_coefficient"])
        modulus = np.hypot(tn, tk)
        chi = {f: float(np.mean(np.concatenate([(n - tn) ** 2, (k - tk) ** 2]) / np.concatenate([(f * modulus) ** 2] * 2))) for f in (0.025, 0.05, 0.10)}
        band = case["meta"]["band"]
        totals.setdefault(band, []).append((len(tn), chi))
        print(f"{case['id']:22s} {len(tn):5d}   {float(np.median(n / tn)):10.2f}           {float(np.median(k / tk)):10.2f}"
              f"            {chi[0.025]:12.1f} {chi[0.05]:8.1f} {chi[0.10]:8.1f}")
    for band, rows in totals.items():
        count = sum(points for points, _ in rows)
        print(f"{band:22s} {count:5d}   all ten metals: chi2 per number "
              + "  ".join(f"{f:.3f}: {sum(points * chi[f] for points, chi in rows) / count:.1f}" for f in (0.025, 0.05, 0.10)))
    print()
    for metal in sorted({case["inputs"]["material"] for case in evaluation.cases}):
        inputs = next(case["inputs"] for case in evaluation.cases if case["inputs"]["material"] == metal)
        plasma_squared, damping = metals.drude_parameters(1.0 / np.array(inputs["given_wavelength_um"]),
                                                          np.array(inputs["given_refractive_index"]), np.array(inputs["given_extinction_coefficient"]))
        print(f"{metal:3s} plasma wavelength {1.0 / math.sqrt(plasma_squared):.3f} um, collision wavelength {1.0 / damping:.1f} um")


if __name__ == "__main__":
    main()
