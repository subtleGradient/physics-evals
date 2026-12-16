#!/usr/bin/env python3
"""Fit of Omega_m and H0 for the rolling-field dark energy of modules/cosmology.py, and a scan of the slope.

    python3 theories/string-swampland/derivations/fit_cosmology.py > theories/string-swampland/derivations/fit_cosmology.out

Rule (evals/cosmology/fit_tools.py, the same for every theory of the pack): the free parameters are fitted
jointly to every counted cosmology eval this theory answers, using the harness's own chi2 of the answers of
modules/cosmology.py.  The counted cosmology cells are therefore IN SAMPLE.  The slope of the potential is NOT
fitted for the row: it is lambda_NEC = sqrt(3/2) of arXiv:1806.08362 Eq. (2.14).

Second part, for the README and not for the row: the same two-parameter fit at other slopes, which gives this
board's own limit on the conjecture's constant c (the paper quotes c <~ 0.6 from its ref. 36).
"""
import math
import sys
from pathlib import Path

from scipy import optimize

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evals" / "cosmology"))
import fit_tools  # noqa: E402

SCAN = (0.0, 0.2, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, math.sqrt(1.5), 1.4)


def main():
    theory = fit_tools.TheoryUnderFit("string-swampland")
    loaded, counted = fit_tools.cosmology_evals()
    fitted_on = [eval_id for eval_id in counted if theory.chi2(loaded[eval_id]) is not None]
    module = fit_tools.pe_theory._REGISTRY["cosmo.cmb_temperature"].__globals__       # the namespace of modules/cosmology.py

    def w_today(omega_m, h0, slope):
        context = fit_tools._Context(theory.constants, dict(theory.parameters, Omega_m=float(omega_m), H0_km_s_mpc=float(h0)), None)
        matter, radiation, _ = module["densities"](context)
        return module["equation_of_state_today"](matter, radiation, slope)

    def objective(omega_m, h0, slope=None):
        if not (0.05 < omega_m < 0.95 and 40.0 < h0 < 100.0):
            return 1e12
        extra = {} if slope is None else {"potential_slope": slope}
        return sum(theory.chi2(loaded[eval_id], Omega_m=omega_m, H0_km_s_mpc=h0, **extra)[0] for eval_id in fitted_on)

    def minimize(function, start):
        found = optimize.minimize(function, start, method="Nelder-Mead", options={"xatol": 1e-6, "fatol": 1e-6, "maxiter": 4000})
        return found.x, found.fun

    print(f"joint fit on {', '.join(fitted_on)}")
    best, minimum = minimize(lambda x: objective(*x), [0.3, 68.0])
    print(f"  slope sqrt(3/2) (the row):  Omega_m = {best[0]:.4f}  H0 = {best[1]:.3f}   chi2 = {minimum:.2f}")
    # Rounding by the pack's rule: Omega_m first (H0 refitted), then H0 at the rounded Omega_m.
    share = fit_tools.ROUNDING_TOLERANCE / 2

    def refit_h0(value):
        found = optimize.minimize_scalar(lambda h0: objective(value, h0), bracket=(best[1] - 1.0, best[1] + 1.0), tol=1e-7)
        return found.x, found.fun

    omega_m = fit_tools.fewest_decimals(best[0], lambda value: refit_h0(value)[1] - minimum, share)
    h0_here = refit_h0(omega_m)[0]
    h0 = fit_tools.fewest_decimals(h0_here, lambda value: objective(omega_m, value) - minimum, 2 * share)
    print(f"  declared (rounded): Omega_m = {omega_m}, H0_km_s_mpc = {h0}   (chi2 rises by {objective(omega_m, h0) - minimum:.3f})")

    print("\nscan of the slope (Omega_m and H0 refitted at each; 0 is flat Lambda-CDM):")
    rows = []
    for slope in SCAN:
        point, chi2 = minimize(lambda x: objective(x[0], x[1], slope), list(best))
        rows.append((slope, chi2))
        print(f"  slope = {slope:.4f}   Omega_m = {point[0]:.4f}  H0 = {point[1]:.3f}   chi2 = {chi2:8.2f}   w today = {w_today(point[0], point[1], slope):+.3f}")
    lowest = min(chi2 for _, chi2 in rows)
    print(f"  lowest chi2 of the scan: {lowest:.2f};  chi2 - lowest: " + ", ".join(f"{slope:.2f}: {chi2 - lowest:+.2f}" for slope, chi2 in rows))

    values = {"Omega_m": omega_m, "H0_km_s_mpc": h0}
    shifted = {"Omega_m": omega_m + 0.01, "H0_km_s_mpc": h0 + 1.0}
    fit_tools.report(theory, loaded, fitted_on, shifted, **values)


if __name__ == "__main__":
    main()
