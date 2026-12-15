#!/usr/bin/env python3
"""Print what each theory answers to each case of the gravity pack, next to the measurement.

    python3 evals/gravity/show_answers.py [eval-name ...] [-t theory ...]

The scoreboard stores scores, not answers; this is the table behind the READMEs.
"""
import argparse
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from harness import evalspec, run, theory as theory_module  # noqa: E402

THEORIES = ["newton", "nordstrom", "asymmetric-tensor-isotropic", "asymmetric-tensor", "status-quo"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("evals", nargs="*")
    parser.add_argument("-t", "--theory", action="append")
    arguments = parser.parse_args()
    names = arguments.evals or sorted(path.parent.name for path in (ROOT / "evals" / "gravity").glob("*/eval.yaml"))
    for name in names:
        evaluation = evalspec.load(f"gravity/{name}")
        print(f"\n## gravity/{name}")
        answers = {}
        for theory in arguments.theory or THEORIES:
            result, replies = run.run_cell(theory_module.load_manifest(theory), evaluation, probes=False)
            answers[theory] = (result["score"]["all"], replies)
        for case in evaluation.cases:
            for output, target in case["targets"].items():
                sigma = float(np.sqrt(np.diag(np.atleast_2d(run.scoring.case_covariance(case, output, np.atleast_1d(np.asarray(target, dtype=float))))))[0])
                print(f"{case['id']:28s} {output:30s} measured {float(np.atleast_1d(target)[0]):.7g} +- {sigma:.3g}")
                for theory, (_, replies) in answers.items():
                    reply = replies[case["id"]]
                    if "outputs" in reply:
                        value = float(np.atleast_1d(reply["outputs"][output])[0])
                        print(f"    {theory:26s} {value:.7g}   ({(value - float(np.atleast_1d(target)[0])) / sigma:+.2f} sigma)")
                    else:
                        print(f"    {theory:26s} {'abstains' if 'abstain' in reply else 'ERROR'}: {str(reply.get('abstain') or reply.get('error'))[:110]}")
        for theory, (score, _) in answers.items():
            closeness = score["closeness"]
            print(f"  {theory:26s} {score['verdict']:8s} closeness {100 * closeness:6.1f}%  chi2/dof {score['chi2_per_dof']:.4g}  ({score['answered']}/{score['cases']} cases)")


if __name__ == "__main__":
    main()
