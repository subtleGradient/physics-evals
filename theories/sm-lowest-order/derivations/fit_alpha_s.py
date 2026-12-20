#!/usr/bin/env python3
"""Fit the one-loop alpha_s(M_Z) of sm-lowest-order on the dev split of particle/alpha-s-running.

    python3 theories/sm-lowest-order/derivations/fit_alpha_s.py

The same procedure as the status quo's fit_alpha_s.py had, with this theory's one-loop running.  The held-out
cases are never read.  (The two helpers below were imported from theories/status-quo/derivations/particle_common.py
until turn 5.)
"""
import importlib.util
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))
from harness import constants as harness_constants  # noqa: E402
from harness import evalspec  # noqa: E402
from harness import theory as harness_theory  # noqa: E402


class Context:
    def __init__(self, constants, parameters):
        self.constants, self.parameters = constants, parameters
        self.outputs, self.calibration = {}, None


def context(theory, **overrides):
    """Constants and parameters exactly as the harness would hand them to the theory."""
    manifest = harness_theory.load_manifest(theory)
    parameters = {entry["name"]: entry["value"] for entry in manifest["parameters"] if "value" in entry}
    parameters.update(overrides)
    return Context(harness_constants.select(manifest["constants"]), parameters)


def module(theory, name):
    """The theory's modules/<name>.py, imported."""
    import pe_theory
    pe_theory._REGISTRY.clear()
    path = ROOT / "theories" / theory / "modules" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"fit_{theory.replace('-', '_')}_{name}", path)
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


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
