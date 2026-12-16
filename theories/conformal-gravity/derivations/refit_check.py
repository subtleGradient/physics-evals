#!/usr/bin/env python3
"""How the published constants of conformal gravity do on SPARC, and what a refit on the dev split would give.

    python3 theories/conformal-gravity/derivations/refit_check.py > theories/conformal-gravity/derivations/refit_check.out

The manifest declares the constants of Mannheim & O'Brien (fitted by them, to their sample, with a
free mass-to-light ratio per galaxy).  This script does NOT change them.  It reports, with the
eval's own chi-squared (galaxies/sparc-rotation-curves, mass-to-light ratio 0.5 for every galaxy):

  1. the pooled chi2 per point of the published constants, on the dev and holdout splits;
  2. a refit of the three constants on the dev split only, and its chi2 on both splits;
  3. the same with one extra number, a common factor on all stellar masses.

The refit is for information: it tells how much of the misfit is the constants and how much is the
functional form.  Run from the repository root.
"""
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "conformal-gravity" / "modules"))

from harness import constants, evalspec, scoring, theory as theory_module  # noqa: E402

import galaxies as conformal  # noqa: E402

NAMES = ("gamma_star_per_m", "gamma_0_per_m", "kappa_per_m2")


class Ctx:
    constants = {}
    parameters = {}
    calibration = None


def chi2(cases, prior, stellar_scale=1.0):
    total, n, per_case = 0.0, 0, []
    for case in cases:
        target = np.asarray(case["targets"]["v_circ_kms"], dtype=float)
        block = scoring.score_block(target, scoring.case_covariance(case, "v_circ_kms", target),
                                    conformal.speed(case["inputs"], Ctx, stellar_scale), prior)
        total, n = total + block["chi2"], n + block["n"]
        per_case.append(block["chi2"] / block["n"])
    return total, n, float(np.median(per_case))


def main():
    manifest = theory_module.load_manifest("conformal-gravity")
    Ctx.constants = constants.select(manifest["constants"])
    published = {parameter["name"]: parameter["value"] for parameter in manifest["parameters"]}
    evaluation = evalspec.load("galaxies/sparc-rotation-curves")
    prior = evaluation.spec["outputs"]["v_circ_kms"]["prior"]
    splits = {name: [case for case in evaluation.cases if case["split"] == name] for name in ("dev", "holdout")}

    def report(label, parameters, stellar_scale=1.0):
        Ctx.parameters = parameters
        print(label)
        print("  " + ",  ".join(f"{name} = {parameters[name]:.3e}" for name in NAMES) + f",  stellar mass factor = {stellar_scale:.3f}")
        for name, cases in splits.items():
            total, n, median = chi2(cases, prior, stellar_scale)
            print(f"  {name:8s} pooled chi2/n = {total / n:7.3f}   median per-galaxy chi2/n = {median:6.2f}   ({len(cases)} galaxies, {n} points)")

    report("published constants (Mannheim & O'Brien, as declared)", dict(published))

    start = np.log10([published[name] for name in NAMES])

    def objective(x, free_scale):
        Ctx.parameters = dict(published, **{name: 10.0 ** value for name, value in zip(NAMES, x[:3])})
        return chi2(splits["dev"], prior, 10.0 ** x[3] if free_scale else 1.0)[0]

    for free_scale, label in ((False, "refit of the three constants on the dev split (for information; not declared)"),
                              (True, "the same with a common factor on all stellar masses")):
        first = np.append(start, 0.0) if free_scale else start
        found = minimize(objective, first, args=(free_scale,), method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 1e-3, "maxiter": 3000})
        found = minimize(objective, found.x, args=(free_scale,), method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 1e-3, "maxiter": 3000})
        parameters = dict(published, **{name: 10.0 ** value for name, value in zip(NAMES, found.x[:3])})
        report(label, parameters, 10.0 ** found.x[3] if free_scale else 1.0)


if __name__ == "__main__":
    main()
