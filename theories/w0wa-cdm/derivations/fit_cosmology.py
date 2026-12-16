#!/usr/bin/env python3
"""Fit of the four numbers of the flat w0-wa-CDM background: Omega_m, w0, wa, H0.

    python3 theories/w0wa-cdm/derivations/fit_cosmology.py > theories/w0wa-cdm/derivations/fit_cosmology.out

Rule (evals/cosmology/fit_tools.py, the same for every theory of the pack, and the data
theories/status-quo/derivations/cosmology_fit.py and theories/chaplygin-gas/derivations/fit_cosmology.py
use): the free parameters are fitted jointly to every counted cosmology eval this theory answers,
using the harness's own chi2 of the answers of modules/cosmology.py.  The evals are single cases
and have no in-eval holdout, so the counted cosmology cells of this theory are IN SAMPLE; the
uncounted evals are the out-of-sample checks.

What is reported: the best fit and its covariance; the same fit with w0 = -1, wa = 0 held (flat
Lambda-CDM), and the difference in chi2 for the two extra numbers, which is what these data say
about evolving dark energy; the declared (rounded) values; the chi2 of every cosmology eval.
"""
import sys
from pathlib import Path

import numpy as np
from scipy import optimize

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evals" / "cosmology"))
import fit_tools  # noqa: E402

NAMES = ("Omega_m", "w0", "wa", "H0_km_s_mpc")


def main():
    theory = fit_tools.TheoryUnderFit("w0wa-cdm")
    loaded, counted = fit_tools.cosmology_evals()
    fitted_on = [eval_id for eval_id in counted if theory.chi2(loaded[eval_id]) is not None]

    def objective(omega_m, w0, wa, h0, evals=fitted_on):
        if not (0.05 < omega_m < 0.95 and -3.0 < w0 < 0.5 and -5.0 < wa < 3.0 and w0 + wa < -0.05 and 40.0 < h0 < 100.0):
            return 1e12
        return sum(theory.chi2(loaded[eval_id], Omega_m=omega_m, w0=w0, wa=wa, H0_km_s_mpc=h0)[0] for eval_id in evals)

    def minimize(function, start):
        found = optimize.minimize(function, start, method="Nelder-Mead", options={"xatol": 1e-7, "fatol": 1e-7, "maxiter": 8000})
        found = optimize.minimize(function, found.x, method="Nelder-Mead", options={"xatol": 1e-8, "fatol": 1e-8, "maxiter": 8000})
        return found.x, found.fun

    print(f"joint fit on {', '.join(fitted_on)}")
    lcdm, chi2_lcdm = minimize(lambda x: objective(x[0], -1.0, 0.0, x[1]), [0.3, 68.0])
    print(f"  w0 = -1, wa = 0 (flat Lambda-CDM):  Omega_m = {lcdm[0]:.4f}  H0 = {lcdm[1]:.3f}   chi2 = {chi2_lcdm:.2f}")
    best, minimum = minimize(lambda x: objective(*x), [lcdm[0], -1.0, 0.0, lcdm[1]])
    steps = np.array([2e-3, 1e-2, 4e-2, 5e-2])
    hessian = np.empty((4, 4))
    for i in range(4):
        for j in range(4):
            shift_i, shift_j = np.eye(4)[i] * steps[i], np.eye(4)[j] * steps[j]
            hessian[i, j] = (objective(*(best + shift_i + shift_j)) - objective(*(best + shift_i - shift_j))
                             - objective(*(best - shift_i + shift_j)) + objective(*(best - shift_i - shift_j))) / (4 * steps[i] * steps[j])
    covariance = 2.0 * np.linalg.inv(hessian)
    sigma = np.sqrt(np.diag(covariance))
    print("  all four free:  " + "   ".join(f"{name} = {value:.4f} +- {error:.4f}" for name, value, error in zip(NAMES, best, sigma))
          + f"   chi2 = {minimum:.2f}")
    print(f"  correlation w0-wa = {covariance[1, 2] / sigma[1] / sigma[2]:+.3f},  Omega_m-w0 = {covariance[0, 1] / sigma[0] / sigma[1]:+.3f}")
    print(f"  chi2(Lambda-CDM) - chi2(w0, wa free) = {chi2_lcdm - minimum:.2f} for two extra parameters")
    for held, label in ((2, "wa = 0 (constant w)"),):
        constant_w, chi2_w = minimize(lambda x: objective(x[0], x[1], 0.0, x[2]), [lcdm[0], -1.0, lcdm[1]])
        print(f"  {label}:  Omega_m = {constant_w[0]:.4f}  w0 = {constant_w[1]:.4f}  H0 = {constant_w[2]:.3f}   chi2 = {chi2_w:.2f}")

    # Rounding, as in the status-quo fit: each number gets the fewest decimals that keep the chi2 within
    # the pack's tolerance, the numbers not yet rounded being re-fitted (wa, then w0, then Omega_m, then H0).
    share = fit_tools.ROUNDING_TOLERANCE / 4

    def refit(fixed):
        """Best chi2 with the parameters in 'fixed' (index -> value) held."""
        free = [i for i in range(4) if i not in fixed]

        def function(x):
            point = list(best)
            for i, value in fixed.items():
                point[i] = value
            for i, value in zip(free, x):
                point[i] = value
            return objective(*point)
        if not free:
            return [], function([])
        found = optimize.minimize(function, [best[i] for i in free], method="Nelder-Mead", options={"xatol": 1e-7, "fatol": 1e-7, "maxiter": 4000})
        return found.x, found.fun

    fixed = {}
    for count, index in enumerate((2, 1, 0, 3), start=1):
        free = [i for i in range(4) if i not in fixed]
        here = refit(fixed)[0][free.index(index)] if fixed else best[index]
        fixed[index] = fit_tools.fewest_decimals(here, lambda value: refit({**fixed, index: value})[1] - minimum, count * share)
    declared = [fixed[i] for i in range(4)]
    print("  declared (rounded): " + ", ".join(f"{name} = {value}" for name, value in zip(NAMES, declared))
          + f"   (chi2 rises by {objective(*declared) - minimum:.3f})")

    without = [eval_id for eval_id in fitted_on if eval_id != "cosmology/shoes-distance-ladder"]
    if len(without) < len(fitted_on):
        late, chi2_late = minimize(lambda x: objective(*x, evals=without), best)
        lcdm_late, chi2_lcdm_late = minimize(lambda x: objective(x[0], -1.0, 0.0, x[1], evals=without), lcdm)
        print("\nfor the record, NOT used for the declared values: the same fit without cosmology/shoes-distance-ladder")
        print("  " + "   ".join(f"{name} = {value:.4f}" for name, value in zip(NAMES, late)) + f"   chi2 = {chi2_late:.2f};"
              f"   Lambda-CDM: chi2 = {chi2_lcdm_late:.2f}  (Delta = {chi2_lcdm_late - chi2_late:.2f})")

    values = dict(zip(NAMES, declared))
    shifted = {"Omega_m": declared[0] + 0.01, "w0": declared[1] + 0.1, "wa": declared[2] - 0.3, "H0_km_s_mpc": declared[3] + 1.0}
    fit_tools.report(theory, loaded, fitted_on, shifted, **values)
    print("\nthe same at the Lambda-CDM fit (w0 = -1, wa = 0), for comparison:")
    fit_tools.report(theory, loaded, fitted_on, shifted, Omega_m=float(lcdm[0]), w0=-1.0, wa=0.0, H0_km_s_mpc=float(lcdm[1]))


if __name__ == "__main__":
    main()
