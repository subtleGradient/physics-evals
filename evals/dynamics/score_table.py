#!/usr/bin/env python3
"""Scores and answers of the reference theories on the dynamics pack, as Markdown.

    python3 evals/dynamics/score_table.py [-t theory ...] [--answers]

The scoreboard stores scores; this prints the table of the pack README and, with --answers, what
each theory answered to each case next to the measurement.  Theories run in the sandbox with probes.
"""
import argparse
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from harness import evalspec, run, scoring, theory as theory_module  # noqa: E402

THEORIES = ["status-quo", "einstein-aether", "einstein-aether-2008", "brans-dicke", "nordstrom", "newton",
            "mond-simple-mu", "dark-matter-emulator", "asymmetric-tensor"]
EVALS = ["gw170817-speed", "gw170817-shapiro-delay", "binary-pulsar-orbital-decay", "double-pulsar-post-keplerian", "solar-system-extra-acceleration",
         "llr-nordtvedt", "g-dot", "preferred-frame-gravity"]


def cell_text(result):
    score = result["score"]["all"]
    if not result.get("implemented"):
        return "—"
    if score["verdict"] == "ABSTAIN":
        return "abstains"
    text = f"{score['verdict']} {100 * score['closeness']:.0f}%"
    if score["answered"] < score["cases"]:
        text += f" ({score['answered']}/{score['cases']})"
    text += f", χ²/dof {score['chi2_per_dof']:.3g}"
    flags = [flag for flag in result["flags"] if not flag.startswith("borrows")]
    return text + (f" [{', '.join(flags)}]" if flags else "")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-t", "--theory", action="append")
    parser.add_argument("--answers", action="store_true")
    arguments = parser.parse_args()
    theories = arguments.theory or THEORIES
    results, replies = {}, {}
    for name in EVALS:
        evaluation = evalspec.load(f"dynamics/{name}")
        for theory in theories:
            results[theory, name], replies[theory, name] = run.run_cell(theory_module.load_manifest(theory), evaluation)
    print("| theory | " + " | ".join(EVALS) + " |")
    print("|---|" + "---|" * len(EVALS))
    for theory in theories:
        print(f"| {theory} | " + " | ".join(cell_text(results[theory, name]) for name in EVALS) + " |")
    if not arguments.answers:
        return
    for name in EVALS:
        evaluation = evalspec.load(f"dynamics/{name}")
        print(f"\n### dynamics/{name}\n")
        print("| case | output | measured | " + " | ".join(theories) + " |")
        print("|---|---|---|" + "---|" * len(theories))
        for case in evaluation.cases:
            for output, target in case["targets"].items():
                target = float(np.atleast_1d(target)[0])
                sigma = float(np.sqrt(scoring.case_covariance(case, output, np.atleast_1d(target))[0, 0]))
                row = []
                for theory in theories:
                    reply = replies[theory, name][case["id"]]
                    if "outputs" in reply:
                        value = float(np.atleast_1d(reply["outputs"][output])[0])
                        row.append(f"{value:.6g} ({(value - target) / sigma:+.3g}σ)")
                    else:
                        row.append("abstains" if "abstain" in reply else "error")
                print(f"| {case['id']} | {output} | {target:.7g} ± {sigma:.2g} | " + " | ".join(row) + " |")


if __name__ == "__main__":
    main()
