#!/usr/bin/env python3
"""Fit the one scale of the rule on the dev split of matter/triboelectric-series.

    python3 theories/work-function-rule/derivations/fit_scale.py > theories/work-function-rule/derivations/fit_scale.out

Least squares through the origin, equal weights, of the measured charge density against the difference of
work functions (mercury minus the midpoint of the material's literature range), over the dev-split
materials that have a tabulated work function.  Equal weights because the published errors are
repeatabilities of a few per cent, far smaller than the scatter about any such line: weighting by them
would let two or three materials decide the scale.  The scatter about the line is the rule's own
uncertainty.  The holdout materials are not read.
"""
import json
import math
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def main():
    dev = json.loads(subprocess.run([str(ROOT / "pe"), "dev-data", "matter/triboelectric-series"],
                                    capture_output=True, text=True, check=True).stdout)
    rows = [(case["id"], case["inputs"]["counter_work_function_ev"] - 0.5 * (case["inputs"]["work_function_lo_ev"] + case["inputs"]["work_function_hi_ev"]),
             case["targets"]["charge_density_uc_m2"]) for case in dev["cases"] if "work_function_lo_ev" in case["inputs"]]
    scale = sum(d * q for _, d, q in rows) / sum(d * d for _, d, q in rows)
    scatter = math.sqrt(sum((q - scale * d) ** 2 for _, d, q in rows) / (len(rows) - 1))
    signs = sum((d > 0) == (q > 0) for _, d, q in rows if q != 0)
    print(f"dev-split materials with a work function: {len(rows)}")
    print(f"scale_uc_m2_per_ev = {scale:.4g}")
    print(f"scatter_uc_m2      = {scatter:.4g}")
    print(f"signs right on the dev split: {signs} of {sum(q != 0 for _, d, q in rows)} (materials with a measured charge of exactly zero left out)")
    for name, difference, charge in rows:
        print(f"  {name:40s} phi_Hg - phi = {difference:+.3f} eV   measured {charge:+8.2f}   rule {scale * difference:+8.2f}")


if __name__ == "__main__":
    main()
