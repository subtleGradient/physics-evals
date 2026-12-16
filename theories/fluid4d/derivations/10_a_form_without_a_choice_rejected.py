#!/usr/bin/env python3
"""A response law that would need no choice of function, looked at for 0.5 and NOT adopted.

The question (docs/KNOBS.md): can P6 give one function with no choice?  One candidate has a story.  P6's
function is a Bose factor, nu - 1 = 1 / (exp(sqrt(y)) - 1).  In the low-acceleration limit sqrt(y) = g / a0
with g the true acceleration, so the same idea written for the true acceleration is

    g = g_N [1 + n(g / a0)],   n(x) = 1 / (exp(x) - 1),   that is   g (1 - exp(-g / a0)) = g_N :

"the pull of visible matter is amplified by the occupation, at the temperature of the medium's de Sitter
horizon, of quanta of energy hbar g / c".  With the Gibbons-Hawking temperature k T = hbar c sqrt(Lambda/3) / 2 pi
this gives a0 = c^2 sqrt(Lambda/3) / 2 pi, the model's tie, and a function with no shape parameter.

Why it is not a derivation and is not adopted:
 1. The 2 pi is put in by the choice of quantum.  Comparing like with like, the Unruh temperature of the
    acceleration g, hbar g / (2 pi c k), against the de Sitter temperature, the 2 pi cancels and a0 = c^2 sqrt(Lambda/3),
    six times too large.  Nothing in P1-P7 says which quantum to take, and the model has no hbar.
 2. Nothing in P1-P7 says that a gravitational pull is amplified by an occupation number.
 3. It fits worse.  Printed below: the dev split of galaxies/sparc-rotation-curves, scored as derivations/03
    scores its four candidates (whose code is reused), at the fitted a0 and at the model's tie.
 4. Had it fitted better, adopting it tonight would have been a fifth candidate chosen with data.

    python3 theories/fluid4d/derivations/10_a_form_without_a_choice_rejected.py > theories/fluid4d/derivations/10_output.txt
"""
import importlib.util
import pathlib
import sys

import numpy as np
import yaml

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from harness import evalspec          # noqa: E402

spec = importlib.util.spec_from_file_location("choose", HERE / "03_choose_constitutive_law.py")
choose = importlib.util.module_from_spec(spec)
spec.loader.exec_module(choose)


def thermal(y):
    """nu(y) = x / y with x (1 - exp(-x)) = y, by Newton's iteration from the low-acceleration root."""
    y = np.asarray(y, dtype=float)
    x = np.sqrt(y) + y
    for _ in range(60):
        x = np.maximum(x - (x * -np.expm1(-x) - y) / (-np.expm1(-x) + x * np.exp(-x)), 1e-12)
    return x / y


choose.LAWS["thermal"] = thermal
parameters = {p["name"]: p["value"] for p in yaml.safe_load((HERE.parent / "observables.d" / "cosmology.yaml").read_text())["parameters"]}
evaluation = evalspec.load("galaxies/sparc-rotation-curves")
tied = choose.tied_scales(parameters["H0_km_s_mpc"], parameters["Omega_m"])["lambda"]
grid = np.geomspace(0.4e-10, 3e-10, 41)
print(f"dev split of galaxies/sparc-rotation-curves; the model's tie a0 = {tied:.3e} m/s^2")
print(f"{'law':9s} {'a0':>8s} {'value m/s2':>11s} {'chi2/dof':>9s} {'closeness':>10s}")
for law in ("bose", "thermal", "simple", "standard"):
    best = min((choose.chi2(evaluation, law, a0)[0], a0) for a0 in grid)[1]
    for label, a0 in (("fitted", best), ("tied", tied)):
        value, dof, closeness = choose.chi2(evaluation, law, a0)
        print(f"{law:9s} {label:>8s} {a0:11.3e} {value / dof:9.2f} {100 * closeness:9.1f}%")
print("nu at y = 1:  bose", round(float(choose.LAWS['bose'](1.0)), 3), " thermal", round(float(thermal(1.0)), 3))
