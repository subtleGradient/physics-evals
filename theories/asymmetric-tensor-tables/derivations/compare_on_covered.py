#!/usr/bin/env python3
"""How the committed tables compare with the formula theories on the nuclides the tables cover.

    python3 theories/asymmetric-tensor-tables/derivations/compare_on_covered.py      (from the repository root)

The scoreboard scores a theory over all cases of an eval, so a table that covers
23 nuclides of 2548 shows a closeness near zero.  This script restricts each
nuclear eval to the cases the table answers and prints, for every theory, the
number answered, the closeness on that subset and the rms residual.
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from harness import evalspec, run, scoring, theory  # noqa: E402

TABLE = "asymmetric-tensor-tables"
OTHERS = ("liquid-drop", "status-quo")
EVALS = ("nuclear/light-nuclei-binding", "nuclear/ame2020-binding-energies", "nuclear/charge-radii",
         "nuclear/mirror-energy-differences", "nuclear/separation-energies", "nuclear/excitation-energies")


def main():
    for eval_id in EVALS:
        try:
            evaluation = evalspec.load(eval_id)
        except evalspec.EvalError:
            continue
        answers = {name: run.run_cell(theory.load_manifest(name), evaluation, probes=False)[1] for name in (TABLE,) + OTHERS}
        covered = [case for case in evaluation.cases if "outputs" in answers[TABLE][case["id"]]]
        subset = evalspec.Eval(evaluation.id, evaluation.directory, evaluation.spec, covered)
        print(f"{eval_id}: {len(covered)} covered cases: {' '.join(case['id'] for case in covered)}")
        for name in (TABLE,) + OTHERS:
            score = scoring.score_eval(subset, {case["id"]: answers[name][case["id"]] for case in covered}, splits=("all",))["all"]
            residuals = [float(np.atleast_1d(answers[name][case["id"]]["outputs"][output])[0]) - target
                         for case in covered if "outputs" in answers[name][case["id"]]
                         for output, target in case["targets"].items()]
            rms = float(np.sqrt(np.mean(np.square(residuals)))) if residuals else float("nan")
            print(f"    {name:26s} answered {score['answered']:3d}/{score['cases']:<3d} closeness on subset {100 * score['closeness']:5.1f}%   "
                  f"rms residual of answered {rms:.3f}")


if __name__ == "__main__":
    main()
