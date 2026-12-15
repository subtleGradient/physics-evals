#!/usr/bin/env python3
"""Fit MOND's a0 on the dev split of galaxies/sparc-rotation-curves.

    python3 theories/mond/derivations/fit_a0.py > theories/mond/derivations/fit_a0.out

Uses the eval's own chi-squared (log-space residuals, full per-galaxy covariance)
on dev cases only.  The holdout split is scored afterwards for reporting and is
not used to choose the value.  Run from the repository root.
"""
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "mond" / "modules"))

from harness import constants, evalspec, scoring  # noqa: E402
import galaxies as mond  # noqa: E402


class Ctx:
    constants = constants.select(["pc", "GM_sun"])
    parameters = {}
    calibration = None


def chi2(a0, cases, prior):
    Ctx.parameters = {"a0_m_s2": a0}
    total, n = 0.0, 0
    for case in cases:
        target = np.asarray(case["targets"]["v_circ_kms"], dtype=float)
        block = scoring.score_block(target, scoring.case_covariance(case, "v_circ_kms", target),
                                    mond.speed(case["inputs"], Ctx), prior)
        total, n = total + block["chi2"], n + block["n"]
    return total, n


def main():
    evaluation = evalspec.load("galaxies/sparc-rotation-curves")
    prior = evaluation.spec["outputs"]["v_circ_kms"]["prior"]
    dev = [case for case in evaluation.cases if case["split"] == "dev"]
    holdout = [case for case in evaluation.cases if case["split"] == "holdout"]
    best = minimize_scalar(lambda x: chi2(10.0 ** x, dev, prior)[0], bounds=(-10.5, -9.5), method="bounded",
                           options={"xatol": 1e-5})
    a0 = 10.0 ** best.x
    # Delta chi2 = 1 interval, and a scaled one (the pooled chi2/n is far above 1).
    grid = np.linspace(best.x - 0.15, best.x + 0.15, 121)
    values = np.array([chi2(10.0 ** x, dev, prior)[0] for x in grid])
    inside = grid[values <= best.fun + 1.0]
    n_dev = chi2(a0, dev, prior)[1]
    scaled = grid[values <= best.fun * (1.0 + 1.0 / n_dev) + best.fun / n_dev]
    print(f"dev cases: {len(dev)}, points: {n_dev}")
    print(f"a0 (best fit, dev)          = {a0:.4e} m/s^2")
    print(f"chi2/n at best fit (dev)    = {best.fun / n_dev:.3f}")
    print(f"Delta chi2 = 1 interval     = [{10 ** inside[0]:.3e}, {10 ** inside[-1]:.3e}]")
    print(f"Delta chi2 = chi2/n interval = [{10 ** scaled[0]:.3e}, {10 ** scaled[-1]:.3e}]")
    rounded = float(f"{a0:.1e}")
    if not 10 ** inside[0] <= rounded <= 10 ** inside[-1]:
        rounded = float(f"{a0:.2e}")
    print(f"value recorded in theory.yaml (fewest digits inside the Delta chi2 = 1 interval): {rounded:.2e}")
    for label, cases in (("dev", dev), ("holdout", holdout)):
        total, n = chi2(rounded, cases, prior)
        print(f"chi2/n with {rounded:.2e} on {label:8s}= {total / n:.3f}  ({n} points)")


if __name__ == "__main__":
    main()
