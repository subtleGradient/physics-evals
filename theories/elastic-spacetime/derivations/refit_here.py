#!/usr/bin/env python3
"""The row's numbers as published, against the same numbers refitted here by the cosmology pack's rule.

    python3 theories/elastic-spacetime/derivations/refit_here.py

The row is scored with the values its authors printed.  Lambda-CDM and the rows that borrow it are scored with
numbers refitted in this repository to the counted cosmology evals (flagged in-sample).  So that the two are
compared on equal terms somewhere, this script applies the same rule to this row (evals/cosmology/fit_tools.py:
joint fit to every counted cosmology eval the theory answers) and prints the chi2 of both.  The refitted
values are NOT used by the row.
"""
import sys
from pathlib import Path

import numpy as np
from scipy import optimize

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evals" / "cosmology"))
import fit_tools  # noqa: E402

NAMES = ["a0","psi"]
BOUNDS = [[1.05,10],[0.01,500]]


def main():
    theory = fit_tools.TheoryUnderFit("elastic-spacetime")
    loaded, counted = fit_tools.cosmology_evals()
    published = {name: theory.parameters[name] for name in NAMES}
    answered = [eval_id for eval_id in loaded if theory.chi2(loaded[eval_id]) is not None]
    moved = dict(published, **{NAMES[0]: published[NAMES[0]] * 1.02})
    sensitive = [eval_id for eval_id in answered if fit_tools.depends_on(theory, loaded[eval_id], published, moved)]
    fitted_on = [eval_id for eval_id in sensitive if eval_id in counted]

    def objective(vector):
        if any(not low < value < high for value, (low, high) in zip(vector, BOUNDS)):
            return 1e12
        return sum(theory.chi2(loaded[eval_id], **dict(zip(NAMES, vector)))[0] for eval_id in fitted_on)

    best = optimize.minimize(objective, [published[name] for name in NAMES], method="Nelder-Mead",
                             options={"xatol": 1e-5, "fatol": 1e-4, "maxiter": 4000})
    refitted = dict(zip(NAMES, best.x))
    print("as published: ", ", ".join(f"{name} = {value:g}" for name, value in published.items()))
    print("refitted here:", ", ".join(f"{name} = {value:.4g}" for name, value in refitted.items()),
          " (jointly on " + ", ".join(fitted_on) + ")")
    print(f"\n{'eval':38s} {'dof':>5s} {'chi2 as published':>18s} {'chi2 refitted':>14s}   role of the eval in the refit")
    for eval_id in sensitive:
        old, new = theory.chi2(loaded[eval_id], **published), theory.chi2(loaded[eval_id], **refitted)
        role = "fitted on this (in-sample)" if eval_id in fitted_on else "not counted (another reduction or an older release of data that are counted)"
        print(f"{eval_id:38s} {old[1]:5d} {old[0]:18.2f} {new[0]:14.2f}   {role}")
    at_bound = [name for name, value, (low, high) in zip(NAMES, best.x, BOUNDS) if min(value - low, high - value) < 0.02 * (high - low)]
    if at_bound:
        print("\nNOTE: the refit ran to the edge of the allowed range in " + ", ".join(at_bound) + ": there is no interior optimum.")
    print(f"\nsum over the evals fitted on: as published {objective([published[name] for name in NAMES]):.2f}, refitted {best.fun:.2f}")


if __name__ == "__main__":
    main()
