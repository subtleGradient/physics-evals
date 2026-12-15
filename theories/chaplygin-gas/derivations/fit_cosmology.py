#!/usr/bin/env python3
"""Fit of the three numbers of the generalized Chaplygin gas background: A_s, alpha, H0.

    python3 theories/chaplygin-gas/derivations/fit_cosmology.py > theories/chaplygin-gas/derivations/fit_cosmology.out

Rule (evals/cosmology/fit_tools.py, the same for every theory of the pack, and the data
theories/status-quo/derivations/cosmology_fit.py uses): the free parameters are fitted jointly to
every counted cosmology eval this theory answers, using the harness's own chi2 of the answers of
modules/cosmology.py.  The evals are single cases and have no in-eval holdout; the uncounted
evals are the out-of-sample checks.

What is reported: the best fit and its covariance; the same fit with alpha held at 0 (flat
Lambda-CDM with separate baryons), and the difference in chi2, which is what the data say about
alpha; the profile of chi2 along alpha; alpha preferred by each shape eval alone.
"""
import sys
from pathlib import Path

import numpy as np
from scipy import optimize

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evals" / "cosmology"))
import fit_tools  # noqa: E402

NAMES = ("A_s", "alpha", "H0_km_s_mpc")


def main():
    theory = fit_tools.TheoryUnderFit("chaplygin-gas")
    loaded, counted = fit_tools.cosmology_evals()
    fitted_on = [eval_id for eval_id in counted if theory.chi2(loaded[eval_id]) is not None]

    def objective(a_s, alpha, h0, evals=fitted_on):
        if not (0.0 < a_s < 1.0 and alpha > -0.9 and 40.0 < h0 < 100.0):
            return 1e12
        return sum(theory.chi2(loaded[eval_id], A_s=a_s, alpha=alpha, H0_km_s_mpc=h0)[0] for eval_id in evals)

    def profile(alpha, evals=fitted_on, start=(0.7, 68.0)):
        found = optimize.minimize(lambda x: objective(x[0], alpha, x[1], evals), start, method="Nelder-Mead",
                                  options={"xatol": 1e-7, "fatol": 1e-7, "maxiter": 4000})
        return found.x, found.fun

    print(f"joint fit on {', '.join(fitted_on)}")
    lcdm, chi2_lcdm = profile(0.0)
    print(f"  alpha = 0 (flat Lambda-CDM):  A_s = {lcdm[0]:.4f}  H0 = {lcdm[1]:.3f}   chi2 = {chi2_lcdm:.2f}")
    free = optimize.minimize(lambda x: objective(*x), [lcdm[0], 0.0, lcdm[1]], method="Nelder-Mead",
                             options={"xatol": 1e-7, "fatol": 1e-7, "maxiter": 8000})
    free = optimize.minimize(lambda x: objective(*x), free.x, method="Nelder-Mead", options={"xatol": 1e-8, "fatol": 1e-8, "maxiter": 8000})
    best, minimum = free.x, free.fun
    steps = np.array([2e-3, 5e-3, 5e-2])
    hessian = np.empty((3, 3))
    for i in range(3):
        for j in range(3):
            shift_i, shift_j = np.eye(3)[i] * steps[i], np.eye(3)[j] * steps[j]
            hessian[i, j] = (objective(*(best + shift_i + shift_j)) - objective(*(best + shift_i - shift_j))
                             - objective(*(best - shift_i + shift_j)) + objective(*(best - shift_i - shift_j))) / (4 * steps[i] * steps[j])
    covariance = 2.0 * np.linalg.inv(hessian)
    sigma = np.sqrt(np.diag(covariance))
    print("  all three free:  " + "   ".join(f"{name} = {value:.4f} +- {error:.4f}" for name, value, error in zip(NAMES, best, sigma))
          + f"   chi2 = {minimum:.2f}")
    print(f"  correlation A_s-alpha = {covariance[0, 1] / sigma[0] / sigma[1]:+.3f},  alpha-H0 = {covariance[1, 2] / sigma[1] / sigma[2]:+.3f}")
    print(f"  chi2(alpha = 0) - chi2(alpha free) = {chi2_lcdm - minimum:.2f} for one extra parameter;"
          f" alpha differs from 0 by {best[1] / sigma[1]:+.2f} sigma")

    # Rounding, as in the status-quo fit: each number gets the fewest decimals that keep the chi2 within
    # the pack's tolerance, the numbers not yet rounded being re-fitted (alpha, then A_s, then H0).
    share = fit_tools.ROUNDING_TOLERANCE / 3

    def best_h0(a_s, alpha):
        found = optimize.minimize_scalar(lambda h0: objective(a_s, alpha, h0), bounds=(best[2] - 5.0, best[2] + 5.0), method="bounded", options={"xatol": 1e-7})
        return found.x, found.fun

    alpha_declared = fit_tools.fewest_decimals(best[1], lambda value: profile(value, start=(best[0], best[2]))[1] - minimum, share)
    a_s_there = profile(alpha_declared, start=(best[0], best[2]))[0][0]
    a_s_declared = fit_tools.fewest_decimals(a_s_there, lambda value: best_h0(value, alpha_declared)[1] - minimum, 2 * share)
    h0_there = best_h0(a_s_declared, alpha_declared)[0]
    h0_declared = fit_tools.fewest_decimals(h0_there, lambda value: objective(a_s_declared, alpha_declared, value) - minimum, 3 * share)
    declared = [a_s_declared, alpha_declared, h0_declared]
    print("  declared (rounded): " + ", ".join(f"{name} = {value}" for name, value in zip(NAMES, declared))
          + f"   (chi2 rises by {objective(*declared) - minimum:.3f})")

    print("\nprofile of chi2 along alpha (A_s and H0 re-fitted at each value):")
    for alpha in (-0.3, -0.2, -0.1, -0.05, 0.0, 0.05, 0.1, 0.2, 0.3, 0.5, 1.0):
        point, value = profile(alpha, start=(best[0], best[2]))
        print(f"  alpha = {alpha:+.2f}   A_s = {point[0]:.4f}  H0 = {point[1]:.3f}   chi2 = {value:8.2f}   (Delta = {value - minimum:+.2f})")

    without = [eval_id for eval_id in fitted_on if eval_id != "cosmology/planck2018-acoustic-scale"]
    if len(without) < len(fitted_on):
        late = optimize.minimize(lambda x: objective(*x, evals=without), best, method="Nelder-Mead", options={"xatol": 1e-7, "fatol": 1e-7, "maxiter": 8000})
        lcdm_late, chi2_lcdm_late = profile(0.0, evals=without)
        print("\nthe same fit without cosmology/planck2018-acoustic-scale (late universe only):")
        print("  " + "   ".join(f"{name} = {value:.4f}" for name, value in zip(NAMES, late.x)) + f"   chi2 = {late.fun:.2f};"
              f"   with alpha = 0: chi2 = {chi2_lcdm_late:.2f}  (Delta = {chi2_lcdm_late - late.fun:.2f})")

    extra = "cosmology/desi-dr2-bao-absolute"
    if extra in loaded and extra not in fitted_on and theory.chi2(loaded[extra]) is not None:
        wider = fitted_on + [extra]
        both = optimize.minimize(lambda x: objective(*x, evals=wider), best, method="Nelder-Mead", options={"xatol": 1e-7, "fatol": 1e-7, "maxiter": 8000})
        lcdm_wider, chi2_lcdm_wider = profile(0.0, evals=wider)
        print(f"\nfor the record, NOT used for the declared values: the same fit with the uncounted {extra} added")
        print("  " + "   ".join(f"{name} = {value:.4f}" for name, value in zip(NAMES, both.x)) + f"   chi2 = {both.fun:.2f};"
              f"   with alpha = 0: chi2 = {chi2_lcdm_wider:.2f}  (Delta = {chi2_lcdm_wider - both.fun:.2f})")
        print(f"  chi2 of {extra} alone: {theory.chi2(loaded[extra], **dict(zip(NAMES, declared)))[0]:.2f} at the declared values,"
              f" {theory.chi2(loaded[extra], **dict(zip(NAMES, [lcdm[0], 0.0, lcdm[1]])))[0]:.2f} at the alpha = 0 fit")

    values = dict(zip(NAMES, declared))
    shifted = {"A_s": declared[0] + 0.02, "alpha": declared[1] - 0.1, "H0_km_s_mpc": declared[2] + 1.0}      # across the A_s-alpha degeneracy
    fit_tools.report(theory, loaded, fitted_on, shifted, **values)


if __name__ == "__main__":
    main()
