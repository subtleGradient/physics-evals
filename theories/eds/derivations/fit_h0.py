#!/usr/bin/env python3
"""H0 of the Einstein-de Sitter model, fitted to cosmology/cosmic-chronometers (its only use).

    python3 theories/eds/derivations/fit_h0.py

The shape E(z) has no parameter, so H0 is a generalised-least-squares amplitude:
H0 = (e^T C^-1 d)/(e^T C^-1 e) with e = E(z_i), d the measured H(z_i) and C the eval's covariance.
The eval is a single case, so all of it is used; there is no in-eval holdout.
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT), str(ROOT / "sdk" / "python")]

from harness import evalspec, scoring  # noqa: E402
from pe_cosmology import Background  # noqa: E402

model = Background(lambda z: (1 + z) ** 1.5, omega_k=0.0)
case = evalspec.load("cosmology/cosmic-chronometers").cases[0]
data = np.asarray(case["targets"]["H_km_s_Mpc"], dtype=float)
cov = scoring.case_covariance(case, "H_km_s_Mpc", data)
shape = model.expansion_rate(case["inputs"]["z"])
weight = np.linalg.solve(cov, shape)
h0 = float(weight @ data) / float(weight @ shape)
sigma = float(weight @ shape) ** -0.5
residual = data - h0 * shape
print(f"H0 = {h0:.2f} +- {sigma:.2f} km/s/Mpc, chi2 = {residual @ np.linalg.solve(cov, residual):.2f} for {data.size - 1} dof")
print(f"declared (rounded to the coarsest place with rounding error below sigma/5): see theory.yaml")
