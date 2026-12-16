#!/usr/bin/env python3
"""H0 of the open universe of visible matter (general relativity, no dark sector), its only fitted number.

    python3 theories/general-relativity/derivations/fit_h0.py

Rule (evals/cosmology/fit_tools.py, the same for every theory of the pack): fitted jointly to
every counted cosmology eval this theory answers, using the harness's own chi2 of the answers of
modules/cosmology.py.  Only the evals with an absolute scale constrain H0; the shape evals
(scale profiled) are listed because they are part of the same sum.
"""
import sys
from pathlib import Path

import numpy as np
from scipy import optimize

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evals" / "cosmology"))
import fit_tools  # noqa: E402


BOUNDS = (5.0, 150.0)


def main():
    theory = fit_tools.TheoryUnderFit("general-relativity")
    loaded, counted = fit_tools.cosmology_evals()
    fitted_on = [eval_id for eval_id in counted if theory.chi2(loaded[eval_id]) is not None]
    objective = lambda h0: sum(theory.chi2(loaded[eval_id], H0_km_s_mpc=h0)[0] for eval_id in fitted_on)  # noqa: E731
    best = optimize.minimize_scalar(objective, bounds=BOUNDS, method="bounded", options={"xatol": 1e-7})
    step = 0.01
    sigma = np.sqrt(2.0 * step ** 2 / (objective(best.x + step) - 2 * best.fun + objective(best.x - step)))
    print(f"joint fit on {', '.join(fitted_on)}")
    print(f"  H0 = {best.x:.3f} +- {sigma:.3f} km/s/Mpc      chi2 = {best.fun:.2f}")
    declared = fit_tools.fewest_decimals(best.x, lambda value: objective(value) - best.fun, fit_tools.ROUNDING_TOLERANCE)
    print(f"  declared (rounded): H0_km_s_mpc = {declared}   (chi2 rises by {objective(declared) - best.fun:.3f})")
    print("\nH0 preferred by each absolute eval alone:")
    for eval_id in fitted_on:
        evaluation = loaded[eval_id]
        if not fit_tools.depends_on(theory, evaluation, {"H0_km_s_mpc": best.x}, {"H0_km_s_mpc": best.x + 1.0}):
            continue
        alone = optimize.minimize_scalar(lambda h0: theory.chi2(evaluation, H0_km_s_mpc=h0)[0], bounds=BOUNDS, method="bounded", options={"xatol": 1e-7})
        bend = (theory.chi2(evaluation, H0_km_s_mpc=alone.x + step)[0] - 2 * alone.fun + theory.chi2(evaluation, H0_km_s_mpc=alone.x - step)[0]) / step ** 2
        print(f"  {eval_id:38s} H0 = {alone.x:.2f} +- {np.sqrt(2 / bend):.2f}   chi2 = {alone.fun:.2f}")
    fit_tools.report(theory, loaded, fitted_on, {"H0_km_s_mpc": declared + 1.0}, H0_km_s_mpc=declared)


if __name__ == "__main__":
    main()
