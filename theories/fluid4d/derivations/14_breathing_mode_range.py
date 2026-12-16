#!/usr/bin/env python3
"""The numbers of "P7 in the laboratory" (README), printed from modules/short_range.py.  Nothing here is scored
and no scored number is read except the two ranges and the smallest separation the eval asks about, which are
read from its data file to show how far the answer is from them.

(a) The range lambda = 1/M of the breathing mode for N = 50, 55, 60 e-folds (the row's postulated N and its
    spread), from the module's function with the row's own parameters and the harness's constants.
(b) The exponent r / lambda at the ranges and the smallest separation of the torsion-balance experiments.
(c) A numerical check of the module's step 5: Phi = -(G m / r)(1 + exp(-M r) / 3) satisfies
    laplacian(Phi) = -R / 6 away from the mass, with R = 2 G m M^2 exp(-M r) / r, and its flux at small r is that
    of a source (4/3) * 4 pi G m, as step 4 requires ((2/3) kappa rho = (4/3) 4 pi G rho).  Units G m = M = 1.

    python3 theories/fluid4d/derivations/14_breathing_mode_range.py > theories/fluid4d/derivations/14_output.txt
"""
import importlib.util
import math
import os
import pathlib
import sys
import types

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[3]
HERE = pathlib.Path(__file__).resolve().parents[1]
os.environ.setdefault("PE_THEORIES", str(ROOT / "theories"))
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(HERE / "modules"))
from harness import constants as harness_constants          # noqa: E402


def load(stem):
    """Load a module of this row under the name the harness gives it."""
    spec = importlib.util.spec_from_file_location(f"theory_module_{stem}", HERE / "modules" / f"{stem}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


load("cosmology")
short_range = load("short_range")
constants = {name: float(value[0]) for name, value in harness_constants.CONSTANTS.items() if isinstance(value[0], (int, float))}
parameters = {p["name"]: p["value"] for p in yaml.safe_load((HERE / "observables.d" / "cosmology.yaml").read_text())["parameters"]}
ctx = types.SimpleNamespace(constants=constants, parameters=parameters)
limits = yaml.safe_load((ROOT / "data" / "eotwash-short-range" / "limits.yaml").read_text())
asked = {"range asked, 2020": limits["lee2020"]["limits_95"][0]["range_m"],
         "smallest separation, 2020": limits["lee2020"]["separation_m"]["min"],
         "range asked, 2006": limits["kapner2007"]["limits_95"][0]["range_m"]}

print("(a), (b)  N = efolds;  M c in 1/s;  lambda = c / (M c) and l = lambda / sqrt(6) in metres")
for efolds in (parameters["efolds"] - parameters["efolds_spread"], parameters["efolds"], parameters["efolds"] + parameters["efolds_spread"]):
    reach = short_range.breathing_mode_range(efolds, ctx)
    print(f"N = {efolds:g}:  M c = {constants['c'] / reach:.3e}   lambda = {reach:.3e}   l = {reach / math.sqrt(6):.3e}")
    for label, distance in asked.items():
        print(f"    {label:26s} r = {distance:.3e} m   r / lambda = {distance / reach:.2e}   "
              f"exp(-r / lambda) = 10^(-{distance / reach / math.log(10):.2e})   orders between r and lambda: {math.log10(distance / reach):.1f}")
print(f"strength of the term: {short_range.STRENGTH:.6f}")

print("(c)  step 5, in units G m = M = 1")
phi = lambda r: -(1 + math.exp(-r) / 3) / r                  # noqa: E731
curvature = lambda r: 2 * math.exp(-r) / r                   # noqa: E731
worst = 0.0
for r in (0.1, 0.3, 1.0, 3.0, 10.0):
    h = 1e-3 * r
    laplacian = (phi(r + h) - 2 * phi(r) + phi(r - h)) / h ** 2 + (phi(r + h) - phi(r - h)) / (h * r)
    worst = max(worst, abs(laplacian + curvature(r) / 6) / (curvature(r) / 6))
    print(f"    r = {r:5.1f}   laplacian(Phi) = {laplacian:+.6e}   -R/6 = {-curvature(r) / 6:+.6e}")
print(f"    largest relative difference: {worst:.1e}")
r, h = 1e-6, 1e-9
print(f"    r^2 dPhi/dr at r = 1e-6: {r ** 2 * (phi(r + h) - phi(r - h)) / (2 * h):.6f}  (4/3 expected)")
