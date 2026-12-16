#!/usr/bin/env python3
"""Departure F1, checked on the dev split: how much does the verdict depend on the form of the smooth law?

    python3 theories/asymmetric-tensor-fork/derivations/compare_yield_laws.py > theories/asymmetric-tensor-fork/derivations/compare_yield_laws.out

Nothing is fitted here.  a0 = c^2 / (2 pi R_h0) with the author's R_h0 throughout.  The script scores, with the
eval's own chi-squared and on DEV cases only, the manuscripts' abrupt law in its pointwise reading and three
smooth laws with the same two limits, and prints for each the excess acceleration it would give at Saturn
(g_N = 6.5e-5 m/s^2), where ranging bounds any anomaly well below 1e-13 m/s^2.  The fork's law was chosen on the
requirement stated in modules/medium.py (no power-law tail above the threshold); this table is the record of
what the alternatives would have done.  Result (compare_yield_laws.out): the three smooth laws agree to 0.02 in
the median galaxy chi2/n, so the galactic verdict does not hang on the form; the 'simple' law is excluded by the
solar system by four orders of magnitude.  The choice still carries a charge in theory.yaml, because the chosen
form was fitted to these galaxies by its authors (McGaugh, Lelli and Schombert 2016).
Run from the repository root.
"""
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))

from harness import constants, evalspec, scoring  # noqa: E402

CONSTANTS = constants.select(["c", "pc", "GM_sun"])
R_H0_MPC = 4200.4                       # the author's fitted scale radius (observables.d/_shared.yaml)
A0 = CONSTANTS["c"] ** 2 / (2 * math.pi * R_H0_MPC * 1e6 * CONSTANTS["pc"])
SATURN_G = 6.5e-5                       # m/s^2, Newtonian pull of the Sun at Saturn

LAWS = {
    "abrupt, pointwise max(1, 1/sqrt(y))   [manuscripts]": lambda y: np.maximum(1.0, 1.0 / np.sqrt(y)),
    "1/2 + sqrt(1/4 + 1/y)                 ['simple']": lambda y: 0.5 + np.sqrt(0.25 + 1.0 / y),
    "sqrt(1/2 + sqrt(1/4 + 1/y^2))         ['standard']": lambda y: np.sqrt(0.5 + np.sqrt(0.25 + 1.0 / y ** 2)),
    "1/(1 - exp(-sqrt(y)))                 [fork, F1]": lambda y: 1.0 / (-np.expm1(-np.sqrt(y))),
}


def speed(inputs, nu):
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    squared = gas * np.abs(gas) + inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)
    squared = np.maximum(squared, 1.0) * 1e6
    radius = np.asarray(inputs["radius_kpc"], dtype=float) * 1e3 * CONSTANTS["pc"]
    return np.sqrt(nu(squared / radius / A0) * squared) / 1e3


def main():
    evaluation = evalspec.load("galaxies/sparc-rotation-curves")
    prior = evaluation.spec["outputs"]["v_circ_kms"]["prior"]
    dev = [case for case in evaluation.cases if case["split"] == "dev"]
    print(f"a0 = c^2/(2 pi R_h0) = {A0:.4e} m/s^2 (R_h0 = {R_H0_MPC} Mpc); dev galaxies: {len(dev)}; nothing fitted")
    print(f"{'law nu(y), y = g_N/a0':<52} {'median chi2/n':>14} {'pooled chi2/n':>14} {'excess at Saturn, m/s^2':>26}")
    for name, nu in LAWS.items():
        per_case, total, points = [], 0.0, 0
        for case in dev:
            target = np.asarray(case["targets"]["v_circ_kms"], dtype=float)
            block = scoring.score_block(target, scoring.case_covariance(case, "v_circ_kms", target), speed(case["inputs"], nu), prior)
            per_case.append(block["chi2"] / block["n"])
            total, points = total + block["chi2"], points + block["n"]
        y = SATURN_G / A0
        excess = SATURN_G * math.exp(-math.sqrt(y)) if "exp" in name else SATURN_G * (float(nu(np.float64(y))) - 1.0)
        print(f"{name:<52} {np.median(per_case):>14.2f} {total / points:>14.2f} {excess:>26.3e}")


if __name__ == "__main__":
    main()
