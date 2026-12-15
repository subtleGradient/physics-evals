#!/usr/bin/env python3
"""How much do the verdicts depend on the correlation model of the 'point-to-point' errors?

    python3 evals/particle/r-ratio-continuum/checks/ptp_sensitivity.py [theory ...]

Runs each theory once through the harness and scores the same answers twice:
with the eval's covariance ('norm-if-alone') and with every point-to-point
systematic error taken as uncorrelated.  Prints chi-squared per window.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))

from harness import evalspec, scoring  # noqa: E402
from harness import theory as theory_module  # noqa: E402
from harness.run import run_cell  # noqa: E402

EVAL = "particle/r-ratio-continuum"


def main(theories):
    evaluation = evalspec.load(EVAL)
    context = evalspec.BuildContext(evaluation.directory)
    shared = context.pack_module()
    build = __import__("importlib.util").util.spec_from_file_location("build", evaluation.directory / "build.py")
    module = __import__("importlib.util").util.module_from_spec(build)
    build.loader.exec_module(module)
    points = shared.read_r_points(context.data(shared.R_FILE))
    alternative = evalspec.Eval(evaluation.id, evaluation.directory, evaluation.spec, [dict(case) for case in evaluation.cases])
    for case, (name, ranges, _) in zip(alternative.cases, module.WINDOWS):
        chosen = [point for point in points if any(low <= point["sqrt_s_gev"] <= high for low, high in ranges)]
        case["cov"] = {"r_hadrons": shared.r_block(chosen, "uncorrelated")["cov"].tolist()}
    for name in theories:
        _, answers = run_cell(theory_module.load_manifest(name), evaluation, probes=False)
        for label, which in (("norm-if-alone", evaluation), ("uncorrelated", alternative)):
            score = scoring.score_eval(which, answers)
            summary = score["all"]
            per_case = "  ".join(f"{row['id']} {sum(block['chi2'] for block in row['blocks'].values()):.1f}/{sum(block['n'] for block in row['blocks'].values())}"
                                 for row in score["per_case"] if row["status"] == "ok")
            print(f"{name:22s} {label:14s} {summary['verdict']:8s} chi2 {summary['chi2']:9.1f} / {summary['dof']}   {per_case}")


if __name__ == "__main__":
    main(sys.argv[1:] or ["status-quo", "sm-lowest-order", "quark-model-no-colour"])
