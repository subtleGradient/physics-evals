#!/usr/bin/env python3
"""Fit the two numbers of the Geiger-Nuttall line on the dev split of radiation/alpha-decay-half-lives.

    python3 theories/geiger-nuttall-law/derivations/fit_line.py

Least squares in log10 of the half-life, every nuclide with the same weight (the misfit is the
law's, not the measurements').  The holdout is not read.
"""
import json
import math
import subprocess
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
data = json.loads(subprocess.run([str(ROOT / "pe"), "dev-data", "radiation/alpha-decay-half-lives"],
                                 capture_output=True, text=True, check=True).stdout)
x = np.array([(c["inputs"]["atomic_number"] - 2) / math.sqrt(c["inputs"]["q_alpha_kev"] / 1000.0) for c in data["cases"]])
y = np.array([math.log10(c["targets"]["alpha_half_life_s"]) for c in data["cases"]])
slope, intercept = np.polyfit(x, y, 1)
residual = y - (slope * x + intercept)
print(f"{len(x)} dev nuclides")
print(f"slope = {slope:.4f}, intercept = {intercept:.3f}; rms residual in log10(T) = {math.sqrt(np.sum(residual ** 2) / (len(x) - 2)):.3f}")
for s, i in ((round(slope, 3), round(intercept, 2)), (round(slope, 2), round(intercept, 1))):
    r = y - (s * x + i)
    print(f"  slope {s}, intercept {i}: rms {math.sqrt(np.sum(r ** 2) / (len(x) - 2)):.3f}")
