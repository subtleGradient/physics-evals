#!/usr/bin/env python3
"""Fit the four effective-range parameters on the dev split of nuclear/np-total-cross-section.

    python3 theories/strong-phenomenology/derivations/nuclear_nn_fit.py          (from the repository root)

Only dev energies up to the declared limit (20 MeV) are used.  Least squares in
ln(sigma), unweighted (the eval's errors are a constant fraction to within 10%).
No model error is fitted: the residuals are below the eval's errors.
"""
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "strong-phenomenology" / "modules"))
from harness import constants, evalspec  # noqa: E402
import nuclear_nn  # noqa: E402

LIMIT_MEV = 20.0
NAMES = ["nn_a_singlet_fm", "nn_r_singlet_fm", "nn_a_triplet_fm", "nn_r_triplet_fm"]


class Context:
    constants = {name: constants.CONSTANTS[name][0] for name in ("c", "hbar", "eV", "m_p", "m_n")}

    def __init__(self, values):
        self.parameters = dict(values, nn_ere_max_t_lab_mev=LIMIT_MEV)


def predict(values, energies):
    ctx = Context(values)
    return np.array([nuclear_nn.np_total_cross_section({"t_lab_mev": energy}, ctx)["sigma_tot_mb"] for energy in energies])


def main():
    cases = evalspec.load("nuclear/np-total-cross-section").cases
    pick = lambda which: [case for case in cases if case["split"] == which and case["inputs"]["t_lab_mev"] <= LIMIT_MEV]
    dev, holdout = pick("dev"), pick("holdout")
    energy = np.array([case["inputs"]["t_lab_mev"] for case in dev])
    target = np.array([case["targets"]["sigma_tot_mb"] for case in dev])
    error = np.array([case["sigma"]["sigma_tot_mb"] for case in dev])
    start = np.array([-20.0, 2.5, 5.0, 1.5])     # signs and rough sizes only: a virtual singlet state, a bound triplet state
    fit = least_squares(lambda x: np.log(predict(dict(zip(NAMES, x)), energy)) - np.log(target), start, xtol=1e-14, ftol=1e-14)
    for digits in range(2, 9):
        rounded = {name: float(f"{value:.{digits}g}") for name, value in zip(NAMES, fit.x)}
        residual = predict(rounded, energy) - target
        if np.sqrt(np.mean((residual / target) ** 2)) <= 1.05 * np.sqrt(np.mean((predict(dict(zip(NAMES, fit.x)), energy) / target - 1) ** 2)) + 1e-5:
            break
    print(f"dev energies used: {energy.tolist()}")
    print(f"unrounded: {dict(zip(NAMES, fit.x.tolist()))}")
    print(f"rounded to {digits} significant digits: {rounded}")
    print("dev   relative residuals (%):", np.round(100 * residual / target, 3).tolist())
    he = np.array([case["inputs"]["t_lab_mev"] for case in holdout])
    ht = np.array([case["targets"]["sigma_tot_mb"] for case in holdout])
    print(f"holdout energies {he.tolist()} relative residuals (%):", np.round(100 * (predict(rounded, he) / ht - 1), 3).tolist())
    print(f"strict chi2 per dev point: {float(np.mean((residual / error) ** 2)):.4f}")


if __name__ == "__main__":
    main()
