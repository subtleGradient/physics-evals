#!/usr/bin/env python3
"""Both treatments of the errors of galaxies/kmos3d-peak-speed, for every theory that has a result file.

The harness scores each galaxy with an independent error (eval.yaml, theory_laden item 8).  Errors common to
all galaxies (item 9) cannot be expressed there.  This script prints, per theory:

  as scored      chi2/dof with the per-galaxy errors, every galaxy independent, in log10 of the speed as the
                 harness does for a loguniform output (recomputed; equal to score.all.chi2_per_dof of the result
                 file, which main() asserts);
  bands          mean of log10(v_measured / v_predicted) in the survey's three redshift bands (z < 1.2, 1.2-1.8,
                 > 1.8) with the standard error of the mean from the scatter of the residuals themselves;
  one offset     the common offset in log10 speed that the theory needs (weighted mean residual) and chi2/dof
                 after removing it: what is left tests trends with redshift, mass and size, not the level;
  band split     difference of the mean residual between the highest and the lowest band, in units of its error:
                 a common offset cannot remove it.

  rule of d/11   the rule committed in theories/fluid4d/derivations/11 (commit c88a79d) applied to THIS eval's
                 inputs: mean residual in the bins z < 1.2 and z > 1.9, CONTRADICTED if either exceeds 0.075 dex in
                 absolute value.  Printed so that the row's own rule can be read off without re-deriving it; it
                 is not this eval's rule.

It was written and committed before any row answered this eval (but after its author had read
theories/fluid4d/derivations/11_output.txt: see selected_for in eval.yaml).

    ./pe run -t <theory> -e galaxies/kmos3d-peak-speed --no-probes -q -j 1
    python3 evals/galaxies/kmos3d-peak-speed/diagnostics.py [theory ...]
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from harness import evalspec  # noqa: E402

EVAL = "galaxies/kmos3d-peak-speed"
BANDS = (("z<1.2", 0.0, 1.2), ("1.2-1.8", 1.2, 1.8), ("z>1.8", 1.8, 9.9))
MASS_COMMON_DEX = 0.075       # half of 0.15 dex: the mass error moved to the speed, if all of it were common
D11_ALLOWANCE_DEX = 0.075     # the allowance of theories/fluid4d/derivations/11 (its own rule, not this eval's)


def analyse(cases, answers):
    rows = []
    for case in cases:
        answer = answers.get(case["id"])
        if not answer or answer.get("v_flat_kms") is None:
            continue
        target, sigma = case["targets"]["v_flat_kms"], case["sigma"]["v_flat_kms"]
        predicted = float(answer["v_flat_kms"])
        residual, sigma_log = math.log10(target / predicted), sigma / (target * math.log(10.0))
        # The output's prior is loguniform, so the harness compares in log10 (harness/scoring.py, score_block).
        rows.append((case["inputs"]["redshift"], residual, sigma_log, -residual / sigma_log))
    if not rows:
        return None
    z, residual, sigma_log, pull = np.array(rows).T
    weight = 1.0 / sigma_log ** 2
    offset = float(np.sum(weight * residual) / np.sum(weight))
    out = {"n": len(rows), "chi2_per_dof": float(np.sum(pull ** 2) / len(rows)),
           "offset": offset, "offset_error": float(1.0 / math.sqrt(np.sum(weight))),
           "chi2_per_dof_one_offset": float(np.sum(weight * (residual - offset) ** 2) / (len(rows) - 1)),
           "rms": float(residual.std(ddof=1)), "bands": {}}
    for name, lo, hi in BANDS:
        chosen = (z >= lo) & (z < hi)
        if chosen.sum() > 1:
            out["bands"][name] = (float(residual[chosen].mean()), float(residual[chosen].std(ddof=1) / math.sqrt(chosen.sum())), int(chosen.sum()))
    first, second = residual[z < 1.2], residual[z > 1.9]
    if len(first) and len(second):
        out["rule_d11"] = (float(first.mean()), int(len(first)), float(second.mean()), int(len(second)),
                           "CONTRADICTED" if max(abs(first.mean()), abs(second.mean())) > D11_ALLOWANCE_DEX else "not contradicted")
    low, high = out["bands"].get(BANDS[0][0]), out["bands"].get(BANDS[2][0])
    if low and high:
        out["split"] = high[0] - low[0]
        out["split_error"] = math.hypot(low[1], high[1])
    return out


def main():
    cases = evalspec.load(EVAL).cases
    names = sys.argv[1:] or sorted(path.parent.name for path in (ROOT / "results").glob("*/" + EVAL.replace("/", "__") + ".json"))
    print(f"{EVAL}: {len(cases)} galaxies.  Residual = log10(v_measured / v_predicted); positive: the theory is too slow.")
    print(f"A common offset of {MASS_COMMON_DEX} dex is what the paper's 0.15 dex mass error allows at one sigma if all of it were common.\n")
    header = ("theory", "n", "chi2/dof scored", *(name for name, _, _ in BANDS), "offset needed", "chi2/dof, offset removed", "band split (high z - low z)",
              "rule of fluid4d/derivations/11: mean at z<1.2 (n), z>1.9 (n), |mean| <= 0.075")
    print("| " + " | ".join(header) + " |")
    print("|" + "---|" * len(header))
    for name in names:
        path = ROOT / "results" / name / (EVAL.replace("/", "__") + ".json")
        if not path.exists():
            continue
        stored = json.loads(path.read_text())
        result = analyse(cases, stored.get("answers") or {})
        if result is not None and result["n"] == len(cases):
            harness_value = stored["score"]["all"]["chi2_per_dof"]
            assert abs(result["chi2_per_dof"] - harness_value) < 1e-6 * max(1.0, harness_value), (name, result["chi2_per_dof"], harness_value)
        if result is None:
            print(f"| {name} | 0 | no answer |" + " |" * (len(header) - 3))
            continue
        bands = [f"{result['bands'][band][0]:+.3f} ± {result['bands'][band][1]:.3f} ({result['bands'][band][2]})" if band in result["bands"] else "" for band, _, _ in BANDS]
        split = f"{result['split']:+.3f} ± {result['split_error']:.3f} ({result['split'] / result['split_error']:+.1f} sigma)" if "split" in result else ""
        print("| " + " | ".join([name, str(result["n"]), f"{result['chi2_per_dof']:.2f}", *bands,
                                 f"{result['offset']:+.3f} ({result['offset'] / MASS_COMMON_DEX:+.1f} x {MASS_COMMON_DEX})",
                                 f"{result['chi2_per_dof_one_offset']:.2f}", split,
                                 "{:+.3f} ({}), {:+.3f} ({}): {}".format(*result["rule_d11"]) if "rule_d11" in result else ""]) + " |")


if __name__ == "__main__":
    main()
