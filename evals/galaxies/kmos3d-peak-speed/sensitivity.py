#!/usr/bin/env python3
"""How the verdict band depends on the one choice that carries the error model: the response with which the
0.15 dex of baryonic-mass error is moved to the speed.  WRITTEN AFTER THE FIRST RUN; it changes nothing in the
eval, whose error model stays as committed (response 1/2).  It is here so that nobody has to take the bands
on trust.

    python3 evals/galaxies/kmos3d-peak-speed/sensitivity.py > evals/galaxies/kmos3d-peak-speed/sensitivity.out
"""
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from harness import evalspec  # noqa: E402

EVAL = "galaxies/kmos3d-peak-speed"
MASS_ERROR_DEX = 0.15
CHOICES = (("as scored: response 1/2", 0.5 * MASS_ERROR_DEX),
           ("response 0.40 (the law of mond at the median acceleration)", 0.40 * MASS_ERROR_DEX),
           ("response 1/3.75, the slope of the local relation (the convention of sparc-btfr)", MASS_ERROR_DEX / 3.75),
           ("response 1/2 and 0.20 dex (the paper's figure for gas)", 0.5 * 0.20))
OTHER = ("velocity", "size", "pressure", "bulge")


def band(value):
    return "PASS" if value <= 2.0 else ("TENSION" if value <= 4.0 else "FAIL")


def main():
    cases = evalspec.load(EVAL).cases
    table = []
    for path in sorted((ROOT / "results").glob("*/" + EVAL.replace("/", "__") + ".json")):
        answers = json.loads(path.read_text()).get("answers") or {}
        if not all(case["id"] in answers and answers[case["id"]].get("v_flat_kms") for case in cases):
            continue
        line = []
        for _, mass_term in CHOICES:
            chi2 = 0.0
            for case in cases:
                terms = case["meta"]["sigma_log10_terms"]
                variance = mass_term ** 2 + sum(terms[name] ** 2 for name in OTHER)
                chi2 += math.log10(case["targets"]["v_flat_kms"] / answers[case["id"]]["v_flat_kms"]) ** 2 / variance
            line.append(chi2 / len(cases))
        table.append((path.parent.name, line))
    print("chi2/dof and band of " + EVAL + " under four sizes of the mass term (dex in speed): "
          + ", ".join(f"{size:.3f}" for _, size in CHOICES) + "\n")
    print("| row | " + " | ".join(label for label, _ in CHOICES) + " |")
    print("|---|" + "---|" * len(CHOICES))
    for name, line in sorted(table, key=lambda item: item[1][0]):
        print(f"| {name} | " + " | ".join(f"{value:.2f} {band(value)}" for value in line) + " |")


if __name__ == "__main__":
    main()
