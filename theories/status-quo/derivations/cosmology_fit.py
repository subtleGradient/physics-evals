#!/usr/bin/env python3
"""Fit of the two flat Lambda-CDM background parameters declared in observables.d/_shared.yaml.

    python3 theories/status-quo/derivations/cosmology_fit.py

Fitted on (all of each; these evals are single cases, so there is no in-eval holdout):

    cosmology/pantheonplus-nodes     shape of the supernova Hubble diagram      -> Omega_m
    cosmology/desi-dr2-bao           shape of the BAO distances                 -> Omega_m
    cosmology/cosmic-chronometers    absolute expansion rate                    -> H0 (and, weakly, Omega_m)

The statistic is the harness's own chi2 (harness.scoring.score_block: same covariance, same
profiled constants), summed over the three evals, minimised over (Omega_m, H0).  Every other
cosmology eval is then out of sample for these two numbers; the script prints their chi2 at the
fitted values so that the record shows what was and was not seen.

The values written to _shared.yaml are rounded to the coarsest decimal place whose rounding
error stays below a fifth of the 1-sigma uncertainty (three decimals for Omega_m, none for H0).
"""
import sys
from pathlib import Path

import numpy as np
from scipy import optimize

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT), str(ROOT / "sdk" / "python")]

from harness import evalspec, scoring  # noqa: E402
from pe_cosmology import Background, answer_bao, answer_distance_modulus, answer_hubble_rate  # noqa: E402

FIT = ("cosmology/pantheonplus-nodes", "cosmology/desi-dr2-bao", "cosmology/cosmic-chronometers")
ANSWER = {"cosmo.distance_modulus": answer_distance_modulus, "cosmo.bao": answer_bao, "cosmo.hubble_rate": answer_hubble_rate}


def model(omega_m, h0):
    return Background(lambda z: np.sqrt(omega_m * (1 + z) ** 3 + 1 - omega_m), omega_k=0.0, h0_km_s_mpc=h0)


def chi2_of(evaluation, omega_m, h0, split="dev"):
    total, points = 0.0, 0
    for case in evaluation.cases:
        if split and case["split"] != split:
            continue
        outputs = ANSWER[evaluation.observable](model(omega_m, h0), case["inputs"])
        for name, target in case["targets"].items():
            target = np.atleast_1d(np.asarray(target, dtype=float))
            block = scoring.score_block(target, scoring.case_covariance(case, name, target), outputs[name],
                                        evaluation.spec["outputs"][name]["prior"],
                                        free_offset=bool(case.get("free_offset", {}).get(name)))
            total += block["chi2"]
            points += block["n"] - block["nuisance"]
    return total, points


def coarsest(value, sigma):
    """value rounded to the coarsest decimal place whose rounding error (half a unit) is below sigma/5."""
    place = int(np.ceil(-np.log10(0.4 * sigma)))
    return round(float(value), place)


def main():
    loaded = {}
    for eval_id in evalspec.discover():
        if not eval_id.startswith("cosmology/"):
            continue
        try:
            evaluation = evalspec.load(eval_id)
        except evalspec.DataMissing as reason:
            print(f"skipped {eval_id}: {reason}")
            continue
        if evaluation.observable in ANSWER:
            loaded[eval_id] = evaluation
    fit = [loaded[eval_id] for eval_id in FIT]

    def objective(parameters):
        return sum(chi2_of(evaluation, *parameters)[0] for evaluation in fit)

    best = optimize.minimize(objective, x0=[0.3, 68.0], method="Nelder-Mead", options={"xatol": 1e-6, "fatol": 1e-8})
    omega_m, h0 = best.x
    # 1-sigma from the curvature of chi2 (Hessian by central differences)
    steps = np.array([1e-3, 0.1])
    hessian = np.zeros((2, 2))
    for i in range(2):
        for j in range(2):
            def shifted(a, b):
                point = best.x.copy()
                point[i] += a * steps[i]
                point[j] += b * steps[j]
                return objective(point)
            hessian[i, j] = (shifted(1, 1) - shifted(1, -1) - shifted(-1, 1) + shifted(-1, -1)) / (4 * steps[i] * steps[j])
    sigma = np.sqrt(np.diag(np.linalg.inv(hessian / 2.0)))
    print(f"joint fit on {', '.join(FIT)}")
    print(f"  Omega_m = {omega_m:.4f} +- {sigma[0]:.4f}      H0 = {h0:.2f} +- {sigma[1]:.2f} km/s/Mpc      chi2 = {best.fun:.2f}")
    rounded = tuple(coarsest(value, error) for value, error in zip(best.x, sigma))
    print(f"  declared (rounded): Omega_m = {rounded[0]}, H0_km_s_mpc = {rounded[1]}")
    print("\nsingle-eval best fits of Omega_m (H0 at the joint value), for the record:")
    for eval_id, evaluation in loaded.items():
        if evaluation.observable == "cosmo.hubble_rate":
            continue
        single = optimize.minimize_scalar(lambda value: chi2_of(evaluation, value, h0, split=None)[0], bounds=(0.05, 0.95), method="bounded")
        width = 1e-3
        curvature = (chi2_of(evaluation, single.x + width, h0, None)[0] - 2 * single.fun + chi2_of(evaluation, single.x - width, h0, None)[0]) / width ** 2
        print(f"  {eval_id:34s} Omega_m = {single.x:.3f} +- {np.sqrt(2 / curvature):.3f}   chi2 = {single.fun:8.2f}")
    print(f"\nchi2 at the declared values (Omega_m = {rounded[0]}, H0 = {rounded[1]}):")
    for eval_id, evaluation in loaded.items():
        chi2, dof = chi2_of(evaluation, *rounded, split=None)
        print(f"  {eval_id:34s} chi2 = {chi2:9.2f}  dof = {dof:5d}   {'fitted on this' if eval_id in FIT else 'out of sample'}")


if __name__ == "__main__":
    main()
