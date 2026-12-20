#!/usr/bin/env python3
"""Fit alpha_s(M_Z) of the status-quo theory on the dev split of particle/alpha-s-running.

    python3 theories/standard-model/derivations/fit_alpha_s.py

Minimizes the eval's own chi-squared (same covariance model, rebuilt here from the
eval's build.py because dev-data prints only the diagonal) over the single
parameter alpha_s_mz.  The held-out cases are never read.
"""
import importlib.util

import numpy as np
from scipy.optimize import minimize_scalar

from particle_common import ROOT, context, module

import sys
sys.path.insert(0, str(ROOT))
from harness import evalspec  # noqa: E402

EVAL = "particle/alpha-s-running"


def main():
    evaluation = evalspec.load(EVAL)
    dev = [case for case in evaluation.cases if case["split"] == "dev"]
    theory = module("standard-model", "particle")

    def chi2(value):
        ctx = context("standard-model", alpha_s_mz=float(value))
        total = 0.0
        for case in dev:
            target = np.asarray(case["targets"]["alpha_s"], dtype=float)
            cov = np.asarray(case["cov"]["alpha_s"]) if "cov" in case else np.diag(np.asarray(case["sigma"]["alpha_s"], dtype=float) ** 2)
            predicted = np.array([theory.alpha_s(mu, ctx) for mu in case["inputs"]["scale_gev"]])
            residual = predicted - target
            total += float(residual @ np.linalg.solve(cov, residual))
        return total

    best = minimize_scalar(chi2, bounds=(0.10, 0.14), method="bounded", options={"xatol": 1e-7})
    points = sum(len(case["targets"]["alpha_s"]) for case in dev)
    # one-sigma interval: where chi2 rises by one
    grid = np.linspace(best.x - 0.01, best.x + 0.01, 401)
    inside = [value for value in grid if chi2(value) <= best.fun + 1.0]
    print(f"dev cases: {[case['id'] for case in dev]} ({points} points)")
    print(f"alpha_s(M_Z) = {best.x:.5f}  (+{max(inside) - best.x:.4f} -{best.x - min(inside):.4f}),  chi2 = {best.fun:.2f} for {points - 1} dof")
    print(f"-> theories/standard-model/observables.d/particle.yaml: alpha_s_mz = {best.x:.4f}")


if __name__ == "__main__":
    main()
