#!/usr/bin/env python3
"""Fit MOG's M0 and r0 on the dev split of galaxies/sparc-rotation-curves.

    python3 theories/mog-stvg/derivations/fit_m0_r0.py > theories/mog-stvg/derivations/fit_m0_r0.out

The same procedure as theories/mond/derivations/fit_a0.py (the eval's own chi-squared, dev cases only; the
holdout is scored afterwards for reporting and is not used to choose the values), so that this row is
treated as theories/mond is.  Also printed: the chi-squared at the authors' own printed values
(Moffat 2005, Eq. 59: M0 = 9.60e11 Msun, r0 = 13.92 kpc; Eq. 60 for dwarfs: 2.40e11 Msun, 6.96 kpc).
Run from the repository root.
"""
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "mog-stvg" / "modules"))

from harness import constants, evalspec, scoring  # noqa: E402
import galaxies as mog  # noqa: E402


class Ctx:
    constants = constants.select(["pc", "GM_sun"])
    parameters = {}
    calibration = None


def chi2(m0, r0, cases, prior):
    Ctx.parameters = {"M0_msun": m0, "r0_kpc": r0}
    total, n = 0.0, 0
    for case in cases:
        target = np.asarray(case["targets"]["v_circ_kms"], dtype=float)
        block = scoring.score_block(target, scoring.case_covariance(case, "v_circ_kms", target),
                                    mog.speed(case["inputs"], Ctx), prior)
        total, n = total + block["chi2"], n + block["n"]
    return total, n


def main():
    evaluation = evalspec.load("galaxies/sparc-rotation-curves")
    prior = evaluation.spec["outputs"]["v_circ_kms"]["prior"]
    dev = [case for case in evaluation.cases if case["split"] == "dev"]
    holdout = [case for case in evaluation.cases if case["split"] == "holdout"]
    n_dev = chi2(9.6e11, 13.92, dev, prior)[1]
    best = None
    for start in ((np.log10(9.6e11), np.log10(13.92)), (11.4, 0.85), (12.5, 1.4), (13.0, 1.8)):
        found = minimize(lambda x: chi2(10.0 ** x[0], 10.0 ** x[1], dev, prior)[0], start, method="Nelder-Mead",
                         options={"xatol": 1e-4, "fatol": 1e-3, "maxiter": 600})
        print(f"start M0 = {10 ** start[0]:.2e}, r0 = {10 ** start[1]:.2f}:  M0 = {10 ** found.x[0]:.4e} Msun, r0 = {10 ** found.x[1]:.3f} kpc, chi2/n = {found.fun / n_dev:.3f}")
        if best is None or found.fun < best.fun:
            best = found
    m0, r0 = 10.0 ** best.x[0], 10.0 ** best.x[1]
    print(f"dev cases: {len(dev)}, points: {n_dev}")
    print(f"best fit (dev): M0 = {m0:.4e} Msun, r0 = {r0:.3f} kpc, chi2/n = {best.fun / n_dev:.3f}")
    # fewest digits that keep the dev chi2 within 1 of the minimum
    for digits in (1, 2, 3, 4):
        m0_r, r0_r = float(f"{m0:.{digits - 1}e}"), float(f"{r0:.{digits - 1}e}")
        if chi2(m0_r, r0_r, dev, prior)[0] <= best.fun + 1.0:
            break
    print(f"values recorded in theory.yaml (fewest digits within Delta chi2 = 1): M0 = {m0_r:.3e} Msun, r0 = {r0_r} kpc")
    for label, (a, b) in (("recorded", (m0_r, r0_r)), ("printed, Eq. 59 (galaxies)", (9.60e11, 13.92)), ("printed, Eq. 60 (dwarfs)", (2.40e11, 6.96))):
        for split, cases in (("dev", dev), ("holdout", holdout)):
            total, n = chi2(a, b, cases, prior)
            print(f"chi2/n with {label:28s} on {split:8s}= {total / n:.3f}  ({n} points)")


if __name__ == "__main__":
    main()
