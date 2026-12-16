#!/usr/bin/env python3
"""Numbers for the README of matter/triboelectric-series; run by hand, never by the harness.

    python3 evals/matter/triboelectric-series/diagnostics.py

Prints how often the sign rule (positive if the solid's work function is below mercury's) is right, using
the midpoint of the literature range and, more leniently, counting a material as undecided when mercury's
work function lies inside the range; and the closeness the harness would give to two answers that contain
no physics: zero for every material, and the mean of the dev split for every material.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from harness import evalspec, scoring          # noqa: E402


def main():
    evaluation = evalspec.load("matter/triboelectric-series")
    for split in ("all", "dev", "holdout"):
        cases = [case for case in evaluation.cases if split in ("all", case["split"])]
        with_phi = [case for case in cases if "work_function_lo_ev" in case["inputs"]]
        right = wrong = zero = inside = inside_right = 0
        for case in with_phi:
            inputs, measured = case["inputs"], case["targets"]["charge_density_uc_m2"]
            metal, lo, hi = inputs["counter_work_function_ev"], inputs["work_function_lo_ev"], inputs["work_function_hi_ev"]
            if measured == 0:
                zero += 1
                continue
            predicted_positive = 0.5 * (lo + hi) < metal
            right += predicted_positive == (measured > 0)
            wrong += predicted_positive != (measured > 0)
            if lo < metal < hi:
                inside += 1
                inside_right += predicted_positive == (measured > 0)
        print(f"{split:8s} {len(cases)} materials, {len(with_phi)} with a work function: sign by midpoint right {right}, wrong {wrong}, "
              f"measured zero {zero}; mercury's value lies inside the literature range for {inside} of them ({inside_right} of those right); "
              f"outside the range: {right - inside_right} right of {right + wrong - inside}")
    dev_mean = sum(case["targets"]["charge_density_uc_m2"] for case in evaluation.cases if case["split"] == "dev") / sum(case["split"] == "dev" for case in evaluation.cases)
    for label, value in (("zero for every material", 0.0), (f"the dev-split mean ({dev_mean:.2f}) for every material", dev_mean)):
        answers = {case["id"]: {"outputs": {"charge_density_uc_m2": value}} for case in evaluation.cases}
        score = scoring.score_eval(evaluation, answers)
        print(f"{label}: closeness {100 * score['all']['closeness']:.1f} % (all), {100 * score['holdout']['closeness']:.1f} % (holdout); "
              f"restricted to the 19 with a work function: ", end="")
        answers = {case["id"]: ({"outputs": {"charge_density_uc_m2": value}} if "work_function_lo_ev" in case["inputs"] else {"abstain": "-"}) for case in evaluation.cases}
        print(f"{100 * scoring.score_eval(evaluation, answers)['all']['closeness']:.1f} %")


if __name__ == "__main__":
    main()
