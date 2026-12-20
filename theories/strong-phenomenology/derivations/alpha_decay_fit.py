#!/usr/bin/env python3
"""Fit the radius parameter of the Gamow formula (modules/alpha_decay.py) on the dev split of
radiation/alpha-decay-half-lives, and the scatter it leaves.

    python3 theories/strong-phenomenology/derivations/alpha_decay_fit.py

Least squares in log10 of the half-life, every nuclide with the same weight: the misfit is the
model's (a factor of order two), not the measurements' (a few percent), so weighting by the
measurement errors would hand the fit to the few most precise half-lives.  The holdout is not read.
"""
import importlib.util
import json
import math
import subprocess
import sys
from pathlib import Path

from scipy.optimize import minimize_scalar

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT))
from harness import constants as constants_module  # noqa: E402

spec = importlib.util.spec_from_file_location("alpha_decay", HERE.parent / "modules" / "alpha_decay.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

CONSTANTS = {name: constants_module.CONSTANTS[name][0] for name in ("alpha", "hbar", "c", "e", "m_u")}
data = json.loads(subprocess.run([str(ROOT / "pe"), "dev-data", "radiation/alpha-decay-half-lives"],
                                 capture_output=True, text=True, check=True).stdout)
cases = data["cases"]


def residuals(r0):
    out = []
    for case in cases:
        inputs = case["inputs"]
        model = module.gamow_half_life_s(inputs["atomic_number"], inputs["mass_number"], inputs["q_alpha_kev"] / 1000.0, r0, CONSTANTS)
        out.append(math.log10(model) - math.log10(case["targets"]["alpha_half_life_s"]))
    return out


best = minimize_scalar(lambda r0: sum(r * r for r in residuals(r0)), bounds=(0.9, 1.8), method="bounded")
fit = residuals(best.x)
rms = math.sqrt(sum(r * r for r in fit) / (len(fit) - 1))
print(f"{len(cases)} dev nuclides")
print(f"r0 = {best.x:.4f} fm; rms residual in log10(T) = {rms:.3f} (one fitted parameter)")
print(f"largest residuals: {min(fit):+.2f}, {max(fit):+.2f}; mean {sum(fit) / len(fit):+.3f}")
for r0 in (round(best.x, 2) - 0.01, round(best.x, 2), round(best.x, 2) + 0.01):
    trial = residuals(r0)
    print(f"  r0 = {r0:.2f}: rms {math.sqrt(sum(r * r for r in trial) / (len(trial) - 1)):.3f}")
