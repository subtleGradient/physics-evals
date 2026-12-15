#!/usr/bin/env python3
"""Fit the one-loop alpha_s(M_Z) of sm-lowest-order on the dev split of particle/alpha-s-running.

    python3 theories/sm-lowest-order/derivations/fit_alpha_s.py

Same procedure as theories/status-quo/derivations/fit_alpha_s.py, with this
theory's one-loop running.  The held-out cases are never read.
"""
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "status-quo" / "derivations"))
from particle_common import ROOT, context, module  # noqa: E402

sys.path.insert(0, str(ROOT))
from harness import evalspec  # noqa: E402


def main():
    evaluation = evalspec.load("particle/alpha-s-running")
    dev = [case for case in evaluation.cases if case["split"] == "dev"]
    theory = module("sm-lowest-order", "particle")

    def chi2(value):
        ctx = context("sm-lowest-order", alpha_s_mz=float(value))
        total = 0.0
        for case in dev:
            target = np.asarray(case["targets"]["alpha_s"], dtype=float)
            cov = np.asarray(case["cov"]["alpha_s"]) if "cov" in case else np.diag(np.asarray(case["sigma"]["alpha_s"], dtype=float) ** 2)
            residual = np.array([theory.alpha_s_one_loop(mu, ctx) for mu in case["inputs"]["scale_gev"]]) - target
            total += float(residual @ np.linalg.solve(cov, residual))
        return total

    best = minimize_scalar(chi2, bounds=(0.10, 0.14), method="bounded", options={"xatol": 1e-7})
    points = sum(len(case["targets"]["alpha_s"]) for case in dev)
    print(f"dev cases: {[case['id'] for case in dev]} ({points} points)")
    print(f"alpha_s(M_Z), one loop = {best.x:.5f},  chi2 = {best.fun:.2f} for {points - 1} dof")


if __name__ == "__main__":
    main()
