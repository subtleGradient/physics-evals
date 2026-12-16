#!/usr/bin/env python3
"""Fit the one number of the fixed-coupling hypothesis: the best constant through the dev split of
particle/alpha-s-running (generalised least squares with the eval's own covariances).

    python3 theories/fixed-coupling-gluons/derivations/fit_constant_coupling.py

Prints the constant, its error and the chi-squared of the constant on the dev split.
"""
import json
import subprocess
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
data = json.loads(subprocess.run([str(ROOT / "pe"), "dev-data", "particle/alpha-s-running"],
                                 capture_output=True, text=True, check=True).stdout)
weight_sum, weighted, blocks = 0.0, 0.0, []
for case in data["cases"]:
    target = np.atleast_1d(np.asarray(case["targets"]["alpha_s"], dtype=float))
    if "cov" in case:
        cov = np.asarray(case["cov"]["alpha_s"], dtype=float)
    else:
        cov = np.diag(np.atleast_1d(np.asarray(case["sigma"]["alpha_s"], dtype=float)) ** 2)
    inverse = np.linalg.inv(cov)
    ones = np.ones(len(target))
    weight_sum += ones @ inverse @ ones
    weighted += ones @ inverse @ target
    blocks.append((case["id"], target, inverse))
constant = weighted / weight_sum
chi2 = sum(float((target - constant) @ inverse @ (target - constant)) for _, target, inverse in blocks)
points = sum(len(target) for _, target, _ in blocks)
print(f"constant alpha_s = {constant:.5f} +- {weight_sum ** -0.5:.5f}; chi2 = {chi2:.1f} for {points} dev points, 1 parameter")
for case_id, target, _ in blocks:
    print(f"  {case_id}: {len(target)} point(s), {target.min():.4f} to {target.max():.4f}")
