#!/usr/bin/env python3
"""Fit of the two numbers of the timescape tracker solution: the void fraction today f_v0 and the dressed H0.

    python3 theories/timescape/derivations/fit_cosmology.py > theories/timescape/derivations/fit_cosmology.out

Rule (evals/cosmology/fit_tools.py, the same for every theory of the pack): the free parameters are
fitted jointly to every counted cosmology eval this theory answers, using the harness's own chi2 of the
answers of modules/cosmology.py.  The evals are single cases and have no in-eval holdout, so the counted
cosmology cells of this theory that were fitted on are IN SAMPLE; the others are the out-of-sample checks.

One exception, a board rule of 2026-12-15: no parameter is fitted on a cell that the row answers with
'stated: false' (an inference of ours, not a printed claim of the theory's authors).  Such an eval is
read from theory.yaml and left out of the fit, so that our inference cannot move the theory's own stated
answers.  For timescape that removes cosmology/desi-dr2-bao (the authors disclaim the comparison: Seifert
et al. 2024, p.2) and cosmology/cmb-temperature (no fitted number enters it).  Until that date the BAO
eval was in the fit; that fit is still printed below, for the record.

Also reported, and NOT used for the declared values: the fit with the implied evals (the previous rule),
the fit to the supernova shape evals alone (the only data the theory's authors accept without a
re-analysis; Seifert et al. 2024, p.2), the fit without the Cepheid ladder, and the chi2 at the author's
own printed numbers (Wiltshire 2007, p.37).
"""
import sys
from pathlib import Path

import numpy as np
from scipy import optimize

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evals" / "cosmology"))
import fit_tools  # noqa: E402
from harness import theory as theory_module  # noqa: E402

NAMES = ("f_v0", "H0_km_s_mpc")


def main():
    theory = fit_tools.TheoryUnderFit("timescape")
    loaded, counted = fit_tools.cosmology_evals()
    answered = [eval_id for eval_id in counted if theory.chi2(loaded[eval_id]) is not None]
    implied = {name for name, entry in theory_module.load_manifest("timescape")["observables"].items()
               if (entry or {}).get("stated") is False}
    fitted_on = [eval_id for eval_id in answered if loaded[eval_id].observable not in implied]
    left_out = [eval_id for eval_id in answered if eval_id not in fitted_on]
    print(f"left out of the fit because the row answers them with 'stated: false': {', '.join(left_out) or 'none'}")

    def objective(f, h0, evals=fitted_on):
        if not (0.02 < f < 0.995 and 40.0 < h0 < 100.0):
            return 1e12
        return sum(theory.chi2(loaded[eval_id], f_v0=f, H0_km_s_mpc=h0)[0] for eval_id in evals)

    def minimize(function, start):
        found = optimize.minimize(function, start, method="Nelder-Mead", options={"xatol": 1e-7, "fatol": 1e-7, "maxiter": 4000})
        return found.x, found.fun

    print(f"joint fit on {', '.join(fitted_on)}")
    best, minimum = minimize(lambda x: objective(*x), [0.7, 68.0])
    steps = np.array([2e-3, 5e-2])
    hessian = np.empty((2, 2))
    for i in range(2):
        for j in range(2):
            si, sj = np.eye(2)[i] * steps[i], np.eye(2)[j] * steps[j]
            hessian[i, j] = (objective(*(best + si + sj)) - objective(*(best + si - sj))
                             - objective(*(best - si + sj)) + objective(*(best - si - sj))) / (4 * steps[i] * steps[j])
    sigma = np.sqrt(np.diag(2.0 * np.linalg.inv(hessian)))
    print("  " + "   ".join(f"{n} = {v:.4f} +- {e:.4f}" for n, v, e in zip(NAMES, best, sigma)) + f"   chi2 = {minimum:.2f}")

    share = fit_tools.ROUNDING_TOLERANCE / 2
    f_declared = fit_tools.fewest_decimals(best[0], lambda v: minimize(lambda x: objective(v, x[0]), [best[1]])[1] - minimum, share)
    h_here = minimize(lambda x: objective(f_declared, x[0]), [best[1]])[0][0]
    h_declared = fit_tools.fewest_decimals(h_here, lambda v: objective(f_declared, v) - minimum, 2 * share)
    print(f"  declared (rounded): f_v0 = {f_declared}, H0_km_s_mpc = {h_declared}   (chi2 rises by {objective(f_declared, h_declared) - minimum:.3f})")

    print("\nfor the record, NOT used for the declared values:")
    for label, subset in (("with the implied evals (the rule until 2026-12-15)", answered),
                          ("supernova shape evals alone", [e for e in fitted_on if loaded[e].observable == "cosmo.distance_modulus"]),
                          ("without cosmology/shoes-distance-ladder", [e for e in fitted_on if e != "cosmology/shoes-distance-ladder"])):
        if not subset:
            continue
        point, value = minimize(lambda x: objective(*x, evals=subset), [0.7, 68.0])
        print(f"  {label}: f_v0 = {point[0]:.4f}  H0 = {point[1]:.3f}   chi2 = {value:.2f}   ({', '.join(subset)})")
    print(f"  at the author's printed f_v0 = 0.759, H0 = 62.0 (Wiltshire 2007, p.37): chi2 = {objective(0.759, 62.0):.2f}")

    values = dict(zip(NAMES, (f_declared, h_declared)))
    fit_tools.report(theory, loaded, fitted_on, {"f_v0": f_declared - 0.02, "H0_km_s_mpc": h_declared + 1.0}, **values)
    print("\nthe same at the author's printed numbers, for comparison:")
    fit_tools.report(theory, loaded, fitted_on, {"f_v0": 0.74, "H0_km_s_mpc": 63.0}, f_v0=0.759, H0_km_s_mpc=62.0)


if __name__ == "__main__":
    main()
