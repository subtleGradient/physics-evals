#!/usr/bin/env python3
"""Fit of the two flat Lambda-CDM background parameters declared in observables.d/_shared.yaml.

    python3 theories/lambda-cdm/derivations/cosmology_fit.py

Rule (evals/cosmology/fit_tools.py, the same for every theory of the pack): Omega_m and H0 are
fitted jointly to every counted cosmology eval this theory answers, using the harness's own
chi2 of the answers of modules/cosmology.py.  Which eval constrains what:

    pantheonplus-nodes, des-dovekie-nodes   shape of the supernova Hubble diagram        -> Omega_m
    desi-dr2-bao                            shape of the BAO distances (ruler profiled)  -> Omega_m
    planck2018-acoustic-scale               angle of the sound horizon in the CMB        -> H0 given Omega_m
    cosmic-chronometers                     absolute expansion rate                      -> H0, weakly
    shoes-distance-ladder                   Cepheid-calibrated absolute distances        -> H0

The acoustic scale is measured to 0.03% and ties H0 to Omega_m almost exactly; the distance
ladder wants a Hubble constant that this tie does not allow, which is the "Hubble tension".  The
fit is repeated without the distance ladder to show how little that eval moves the answer.
"""
import sys
from pathlib import Path

import numpy as np
from scipy import optimize

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evals" / "cosmology"))
import fit_tools  # noqa: E402


def fit(theory, evaluations):
    def objective(omega_m, h0):
        return sum(theory.chi2(evaluation, Omega_m=omega_m, H0_km_s_mpc=h0)[0] for evaluation in evaluations)

    def best_h0(omega_m):
        found = optimize.minimize_scalar(lambda h0: objective(omega_m, h0), bounds=(55.0, 85.0), method="bounded", options={"xatol": 1e-7})
        return found.x, found.fun

    profile = optimize.minimize_scalar(lambda omega_m: best_h0(omega_m)[1], bounds=(0.2, 0.45), method="bounded", options={"xatol": 1e-7})
    omega_m = profile.x
    h0, minimum = best_h0(omega_m)
    step = 2e-3
    upper, lower = best_h0(omega_m + step), best_h0(omega_m - step)
    sigma_m = float(np.sqrt(2.0 * step ** 2 / (upper[1] - 2 * minimum + lower[1])))
    slope = (upper[0] - lower[0]) / (2 * step)
    step_h = 0.02
    at_fixed = float(np.sqrt(2.0 * step_h ** 2 / (objective(omega_m, h0 + step_h) - 2 * minimum + objective(omega_m, h0 - step_h))))
    return {"Omega_m": omega_m, "H0": h0, "chi2": minimum, "sigma_m": sigma_m, "sigma_h": float(np.hypot(slope * sigma_m, at_fixed)),
            "slope": slope, "at_fixed": at_fixed, "objective": objective, "best_h0": best_h0}


def main():
    theory = fit_tools.TheoryUnderFit("lambda-cdm")
    loaded, counted = fit_tools.cosmology_evals()
    fitted_on = [eval_id for eval_id in counted if theory.chi2(loaded[eval_id]) is not None]
    result = fit(theory, [loaded[eval_id] for eval_id in fitted_on])
    print(f"joint fit on {', '.join(fitted_on)}")
    print(f"  Omega_m = {result['Omega_m']:.4f} +- {result['sigma_m']:.4f}      H0 = {result['H0']:.3f} +- {result['sigma_h']:.3f} km/s/Mpc"
          f"      chi2 = {result['chi2']:.2f}")
    print(f"  (H0 moves by {result['slope'] * 0.01:+.2f} for +0.01 in Omega_m; at fixed Omega_m it is fixed to +- {result['at_fixed']:.3f})")

    minimum = result["chi2"]
    declared_m = fit_tools.fewest_decimals(result["Omega_m"], lambda value: result["best_h0"](value)[1] - minimum, fit_tools.ROUNDING_TOLERANCE / 2)
    h0_there = result["best_h0"](declared_m)[0]
    declared_h = fit_tools.fewest_decimals(h0_there, lambda value: result["objective"](declared_m, value) - minimum, fit_tools.ROUNDING_TOLERANCE)
    print(f"  declared (rounded): Omega_m = {declared_m}, H0_km_s_mpc = {declared_h}"
          f"   (chi2 rises by {result['objective'](declared_m, declared_h) - minimum:.3f})")

    without = [eval_id for eval_id in fitted_on if eval_id != "cosmology/shoes-distance-ladder"]
    other = fit(theory, [loaded[eval_id] for eval_id in without])
    print(f"\nthe same fit without cosmology/shoes-distance-ladder:")
    print(f"  Omega_m = {other['Omega_m']:.4f} +- {other['sigma_m']:.4f}      H0 = {other['H0']:.3f} +- {other['sigma_h']:.3f}      chi2 = {other['chi2']:.2f}")
    ladder = loaded["cosmology/shoes-distance-ladder"]
    print(f"  distance-ladder chi2 at that point: {theory.chi2(ladder, Omega_m=other['Omega_m'], H0_km_s_mpc=other['H0'])[0]:.2f};"
          f" at the joint fit: {theory.chi2(ladder, Omega_m=result['Omega_m'], H0_km_s_mpc=result['H0'])[0]:.2f}")

    fit_tools.report(theory, loaded, fitted_on, {"Omega_m": declared_m + 0.01, "H0_km_s_mpc": declared_h + 1.0},
                     Omega_m=declared_m, H0_km_s_mpc=declared_h)

    print("\nfor the record, Omega_m preferred by each shape eval alone (scale profiled, H0 irrelevant):")
    for eval_id, evaluation in loaded.items():
        if not any(case.get("free_offset") for case in evaluation.cases):
            continue
        single = optimize.minimize_scalar(lambda value: theory.chi2(evaluation, Omega_m=value, H0_km_s_mpc=declared_h)[0], bounds=(0.05, 0.95), method="bounded")
        width = 1e-3
        bend = (theory.chi2(evaluation, Omega_m=single.x + width, H0_km_s_mpc=declared_h)[0] - 2 * single.fun
                + theory.chi2(evaluation, Omega_m=single.x - width, H0_km_s_mpc=declared_h)[0]) / width ** 2
        print(f"  {eval_id:38s} Omega_m = {single.x:.3f} +- {np.sqrt(2 / bend):.3f}   chi2 = {single.fun:8.2f}")


if __name__ == "__main__":
    main()
