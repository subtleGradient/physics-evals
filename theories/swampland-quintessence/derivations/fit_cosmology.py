#!/usr/bin/env python3
"""Fit of the background of swampland-quintessence: Omega_m and H0 at the postulated slope, and what the data say about the slope.

    python3 theories/swampland-quintessence/derivations/fit_cosmology.py > theories/swampland-quintessence/derivations/fit_cosmology.out

Rule (evals/cosmology/fit_tools.py, the same for every theory of the pack): the free parameters
are fitted jointly to every counted cosmology eval this theory answers, with the harness's own
chi2 of the answers of modules/cosmology.py.

The slope lambda of V = V0 exp(-lambda phi) is NOT fitted in the row: the conjecture says "of
order 1" and the row takes 1.  This script fits Omega_m and H0 at lambda = 1 (the declared
values) and reports, for the README, the profile of chi2 along lambda (lambda = 0 is flat
Lambda-CDM) and the best lambda if it were free.
"""
import sys
from pathlib import Path

import numpy as np
from scipy import optimize

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evals" / "cosmology"))
import fit_tools  # noqa: E402

NAMES = ("Omega_m", "H0_km_s_mpc")
POSTULATED_SLOPE = 1.0


def main():
    theory = fit_tools.TheoryUnderFit("swampland-quintessence")
    loaded, counted = fit_tools.cosmology_evals()
    fitted_on = [eval_id for eval_id in counted if theory.chi2(loaded[eval_id]) is not None]
    module = load_module()

    def objective(slope, omega_m, h0, evals=fitted_on):
        if not (0.0 <= slope < 2.4 and 0.05 < omega_m < 0.95 and 40.0 < h0 < 100.0):
            return 1e12
        try:
            return sum(theory.chi2(loaded[eval_id], potential_slope=slope, Omega_m=omega_m, H0_km_s_mpc=h0)[0] for eval_id in evals)
        except Exception:
            return 1e12

    def profile(slope, start=(0.3, 68.0)):
        found = optimize.minimize(lambda p: objective(slope, p[0], p[1]), start, method="Nelder-Mead",
                                  options={"xatol": 1e-6, "fatol": 1e-6, "maxiter": 3000})
        return found.x, found.fun

    def equation_of_state(slope, omega_m, h0):
        omega_r = float(module.photon_density(theory_context(theory)) * (1 + module.neutrino_to_photon_density(theory.parameters["N_eff"])) / (h0 / 100) ** 2)
        return module.field_history(float(slope), float(omega_m), omega_r)[2]

    print(f"joint fit on {', '.join(fitted_on)}")
    print("\nprofile of chi2 along the slope lambda (Omega_m and H0 re-fitted at each value; lambda = 0 is flat Lambda-CDM):")
    rows, start = [], (0.295, 68.85)
    for slope in (0.0, 0.2, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.2, 2 ** 0.5, 1.6):
        point, value = profile(slope, start=start)
        start = tuple(point)
        rows.append((slope, point, value))
        print(f"  lambda = {slope:6.4f}   Omega_m = {point[0]:.4f}  H0 = {point[1]:.3f}   field w today = {equation_of_state(slope, *point):+.3f}"
              f"   chi2 = {value:9.2f}   (Delta to lambda = 0: {value - rows[0][2]:+.2f})")
    best_row = min(rows, key=lambda row: row[2])
    free = optimize.minimize(lambda p: objective(*p), [max(best_row[0], 0.05), *best_row[1]], method="Nelder-Mead",
                             options={"xatol": 1e-7, "fatol": 1e-7, "maxiter": 6000})
    print(f"\n  slope free:  lambda = {free.x[0]:.3f}   Omega_m = {free.x[1]:.4f}   H0 = {free.x[2]:.3f}   chi2 = {free.fun:.2f}"
          f"   (Delta to lambda = 0: {free.fun - rows[0][2]:+.2f} for one extra number)")
    inside = [row[0] for row in rows if row[2] - free.fun < 4.0]
    print(f"  grid values of lambda within Delta chi2 = 4 of the best: {min(inside):.2f} to {max(inside):.2f}")

    at_one = next(row for row in rows if row[0] == POSTULATED_SLOPE)
    best, minimum = at_one[1], at_one[2]
    share = fit_tools.ROUNDING_TOLERANCE / 2

    def best_h0(omega_m):
        found = optimize.minimize_scalar(lambda h0: objective(POSTULATED_SLOPE, omega_m, h0), bounds=(best[1] - 5.0, best[1] + 5.0),
                                         method="bounded", options={"xatol": 1e-7})
        return found.x, found.fun

    omega_declared = fit_tools.fewest_decimals(best[0], lambda value: best_h0(value)[1] - minimum, share)
    h0_declared = fit_tools.fewest_decimals(best_h0(omega_declared)[0], lambda value: objective(POSTULATED_SLOPE, omega_declared, value) - minimum, 2 * share)
    declared = [omega_declared, h0_declared]
    print(f"\nat the postulated slope lambda = {POSTULATED_SLOPE}:  Omega_m = {best[0]:.4f}  H0 = {best[1]:.3f}  chi2 = {minimum:.2f}")
    print("  declared (rounded): " + ", ".join(f"{name} = {value}" for name, value in zip(NAMES, declared))
          + f"   (chi2 rises by {objective(POSTULATED_SLOPE, *declared) - minimum:.3f})")
    print(f"  field equation of state today at the declared values: w = {equation_of_state(POSTULATED_SLOPE, *declared):+.3f}")

    values = dict(zip(NAMES, declared), potential_slope=POSTULATED_SLOPE)
    shifted = {"Omega_m": declared[0] + 0.02, "H0_km_s_mpc": declared[1] + 1.0, "potential_slope": POSTULATED_SLOPE}
    fit_tools.report(theory, loaded, fitted_on, shifted, **values)


def load_module():
    """The theory's module a second time, for its helper functions; its observables are captured, not registered again."""
    import importlib.util

    import pe_theory
    path = Path(__file__).resolve().parents[1] / "modules" / "cosmology.py"
    spec = importlib.util.spec_from_file_location("swampland_quintessence_helpers", path)
    module = importlib.util.module_from_spec(spec)
    previous, pe_theory._CAPTURE = pe_theory._CAPTURE, {}
    try:
        spec.loader.exec_module(module)
    finally:
        pe_theory._CAPTURE = previous
    return module


def theory_context(theory):
    class Context:
        constants = theory.constants
    return Context


if __name__ == "__main__":
    main()
