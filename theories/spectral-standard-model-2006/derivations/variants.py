#!/usr/bin/env python3
"""Which reading of the paper's Higgs-mass calculation reproduces its printed lambda(M_Z) = 0.241?

The paper (p. 55) says: "The numerical solution to these equations with the boundary value lambda0 = 0.356
at Lambda = 10^17 GeV gives lambda(M_Z) ~ 0.241 and a Higgs mass of the order of 170 GeV."  It does not say
which top Yukawa trajectory enters Eq. (5.13).  This script tries the readings.
"""
import math
import sys
from pathlib import Path
from types import SimpleNamespace

import yaml
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

here = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(here.parent.parent / "sdk" / "python"))
sys.path.insert(0, str(here.parent.parent))
sys.path.insert(0, str(here / "modules"))
import spectral_action as sa  # noqa: E402
from harness.constants import CONSTANTS  # noqa: E402

manifest = yaml.safe_load((here / "theory.yaml").read_text())
p = {q["name"]: q["value"] for q in manifest["parameters"]}
low = (p["g1_mz"], p["g2_mz"], p["g3_mz"])
t_top = math.log(p["unification_scale_gev"] / CONSTANTS["m_Z"][0])


def lam_low(y_top, lam_top):
    s = solve_ivp(sa.slopes, (t_top, 0.0), [y_top, lam_top], args=(low,), rtol=1e-10, atol=1e-12)
    return s.y[0][-1], s.y[1][-1]


for target in (0.90, 0.95, 1.00, 1.04, 1.102):
    y_top = brentq(lambda y: lam_low(y, 0.356)[0] - target, 0.2, 0.8)
    y0, l0 = lam_low(y_top, 0.356)
    print(f"y_t(M_Z) = {y0:.3f} (y_t(Lambda) = {y_top:.3f}), lambda(Lambda) = 0.356 -> lambda(M_Z) = {l0:.4f}, sqrt(2 lambda) x 245.6 = {math.sqrt(2*l0)*245.6:.1f} GeV")
for y_top in (0.0,):
    y0, l0 = lam_low(1e-9, 0.356)
    print(f"no Yukawa at all: lambda(M_Z) = {l0:.4f}")
