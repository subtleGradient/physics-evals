#!/usr/bin/env python3
"""Fit one constant per series of Rydberg's formula on the dev split of atomic/sodium-term-values.

    python3 theories/rydberg-1890/derivations/fit_defects.py

Rydberg's formula for a series:  term value = N0 / (n - delta)^2.  N0 is taken as today's Rydberg
energy for the mass of the sodium nucleus (Rydberg fitted it too; it is not fitted here).  One delta
per l, both j of a doublet together; least squares in log10 of the term value, every level with the
same weight (the misfit is the formula's, not the measurements').  The holdout is not read.
"""
import json
import math
import subprocess
import sys
from pathlib import Path

from scipy.optimize import minimize_scalar

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from harness.constants import CONSTANTS  # noqa: E402

alpha, m_e, c, e, m_u = (CONSTANTS[name][0] for name in ("alpha", "m_e", "c", "e", "m_u"))
data = json.loads(subprocess.run([str(ROOT / "pe"), "dev-data", "atomic/sodium-term-values"],
                                 capture_output=True, text=True, check=True).stdout)
series = {}
for case in data["cases"]:
    inputs = case["inputs"]
    nucleus = inputs["nuclear_mass_u"] * m_u
    rydberg_ev = 0.5 * alpha ** 2 * c ** 2 * m_e * nucleus / (m_e + nucleus) / e
    series.setdefault(int(inputs["l"]), []).append((inputs["n"], case["targets"]["term_value_ev"], rydberg_ev))

for l, levels in sorted(series.items()):
    def misfit(delta):
        return sum((math.log10(ry / (n - delta) ** 2) - math.log10(t)) ** 2 for n, t, ry in levels)
    best = minimize_scalar(misfit, bounds=(-0.5, 2.5), method="bounded", options={"xatol": 1e-10})
    rms = math.sqrt(best.fun / max(len(levels) - 1, 1))
    singles = [n - math.sqrt(ry / t) for n, t, ry in levels]
    print(f"l = {l}: {len(levels)} dev levels, delta = {best.x:.5f}, rms residual {rms:.2e} dex; "
          f"level by level {min(singles):.4f} to {max(singles):.4f}")
