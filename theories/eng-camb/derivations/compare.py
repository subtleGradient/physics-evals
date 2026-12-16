#!/usr/bin/env python3
"""Compare the answers of two rows question by question: how far is one implementation from another?

    python3 theories/eng-camb/derivations/compare.py eng-camb status-quo 'cosmology/*'

For every eval both rows answer, prints the largest and the median relative difference of the answers
and, for scale, the median relative measurement error of the eval.  Run from the root of the repository.
Nothing is written.  The two rows are run as the harness runs them (no probes).
"""
import fnmatch
import sys

import numpy as np

sys.path.insert(0, ".")
from harness import evalspec, scoring, theory as theory_module   # noqa: E402
from harness.run import run_cell                                 # noqa: E402


def main(first, second, patterns):
    manifests = [theory_module.load_manifest(first), theory_module.load_manifest(second)]
    print(f"{'eval':44s} {'output':28s} {'max |rel diff|':>14s} {'median':>10s} {'median rel err of data':>24s}   verdicts")
    for eval_id in evalspec.discover():
        if not any(fnmatch.fnmatch(eval_id, pattern) for pattern in patterns):
            continue
        try:
            evaluation = evalspec.load(eval_id)
        except Exception as error:
            print(f"{eval_id:44s} skipped: {error}")
            continue
        if any(evaluation.observable not in manifest["observables"] for manifest in manifests):
            continue
        scoring.available_by_case(evaluation)
        cells = [run_cell(manifest, evaluation, probes=False) for manifest in manifests]
        verdicts = " / ".join(cell[0]["score"]["all"]["verdict"] for cell in cells)
        differences, errors = {}, {}
        for case in evaluation.cases:
            replies = [cell[1].get(case["id"], {}).get("outputs") for cell in cells]
            if replies[0] is None or replies[1] is None:
                continue
            for name in case["targets"]:
                if name not in replies[0] or name not in replies[1]:
                    continue
                a, b = (np.atleast_1d(np.asarray(reply[name], dtype=float)) for reply in replies)
                if evaluation.id.split("/")[0] == "cosmology" and name in ("mu_mag",) and "absolute" not in evaluation.observable:
                    a, b = a - a.mean(), b - b.mean()                      # the evals profile the constant
                    scale = np.ones_like(a)                                # magnitudes: absolute differences
                else:
                    scale = np.where(b != 0, np.abs(b), 1.0)
                differences.setdefault(name, []).extend(np.abs(a - b) / scale)
                sigma = case.get("sigma", {}).get(name)
                if sigma is not None:
                    target = np.atleast_1d(np.asarray(case["targets"][name], dtype=float))
                    errors.setdefault(name, []).extend(np.atleast_1d(np.asarray(sigma, dtype=float)) / np.where(target != 0, np.abs(target), 1.0) if scale.mean() != 1.0 else np.atleast_1d(np.asarray(sigma, dtype=float)))
        if not differences:
            print(f"{eval_id:44s} no question answered by both   {verdicts}")
        for name, values in differences.items():
            error = f"{np.median(errors[name]):24.3g}" if name in errors else f"{'(covariance)':>24s}"
            print(f"{eval_id:44s} {name:28s} {np.max(values):14.3g} {np.median(values):10.3g} {error}   {verdicts}")


if __name__ == "__main__":
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
