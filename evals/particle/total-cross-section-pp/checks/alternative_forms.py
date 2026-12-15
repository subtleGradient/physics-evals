#!/usr/bin/env python3
"""What can this eval tell apart?  Five parametrizations, each fitted on the dev split
(sqrt(s) < 1 TeV) and then confronted with the holdout.

    python3 evals/particle/total-cross-section-pp/checks/alternative_forms.py

This is a check of the eval, not a theory: it shows which conclusions depend on
the number of free parameters rather than on the form of the rise.  Starting
values are round numbers of the right size.
"""
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from harness import evalspec  # noqa: E402
from harness.constants import CONSTANTS  # noqa: E402

GEV = CONSTANTS["eV"][0] * 1e9
PROTON = CONSTANTS["m_p"][0] * CONSTANTS["c"][0] ** 2 / GEV
HBARC2_MB = (CONSTANTS["hbar"][0] * CONSTANTS["c"][0] / GEV) ** 2 * 1e31


def log_squared(p, s, sign, degenerate=False):
    if degenerate:
        m, const, r1, r2, eta1 = p
        eta2 = eta1
    else:
        m, const, r1, eta1, r2, eta2 = p
    x = s / (2 * PROTON + m) ** 2
    return math.pi * HBARC2_MB / m ** 2 * np.log(x) ** 2 + const + r1 * x ** -eta1 + sign * r2 * x ** -eta2


FORMS = [
    # (label, free parameters, function(p, s, sign) with sign = -1 for pp and +1 for pbar-p, start)
    ("log^2 s + const + two Regge powers (PDG form)", 6, log_squared, [2.0, 35.0, 13.0, 0.5, 7.0, 0.5]),
    ("log^2 s + const + one Regge exponent", 5, lambda p, s, sign: log_squared(p, s, sign, True), [2.0, 35.0, 13.0, 7.0, 0.5]),
    ("power s^eps + two Regge powers", 6, lambda p, s, sign: p[0] * s ** p[1] + p[2] * s ** -p[3] + sign * p[4] * s ** -p[5], [20.0, 0.08, 60.0, 0.4, 30.0, 0.5]),
    ("power s^eps + one Regge exponent (Donnachie-Landshoff form)", 5, lambda p, s, sign: p[0] * s ** p[1] + (p[3] if sign < 0 else p[4]) * s ** -p[2], [20.0, 0.08, 0.45, 55.0, 100.0]),
    ("constant + two Regge powers (pomeron intercept exactly 1)", 5, lambda p, s, sign: p[0] + p[1] * s ** -p[2] + sign * p[3] * s ** -p[4], [40.0, 30.0, 0.3, 20.0, 0.5]),
]


def residuals(p, form, cases):
    parts = []
    for case in cases:
        s = np.asarray(case["inputs"]["sqrt_s_gev"]) ** 2
        sign = 1 if case["inputs"]["projectile"] == "pbar" else -1
        target, error = np.asarray(case["targets"]["sigma_tot_mb"]), np.asarray(case["sigma"]["sigma_tot_mb"])
        parts.append((np.log10(np.abs(form(p, s, sign))) - np.log10(target)) / (error / (target * np.log(10.0))))
    return np.concatenate(parts)


def main():
    cases = evalspec.load("particle/total-cross-section-pp").cases
    dev = [case for case in cases if case["split"] == "dev"]
    holdout = [case for case in cases if case["split"] == "holdout"]
    lhc = [case for case in cases if case["id"] == "pp-lhc"]
    rows = []
    for label, count, form, start in FORMS:
        fit = least_squares(residuals, start, args=(form, dev), x_scale="jac")
        rows.append((label, count, form, fit.x))
    print(f"{'form':62s} free  chi2 dev/{sum(len(c['targets']['sigma_tot_mb']) for c in dev)}  holdout/{sum(len(c['targets']['sigma_tot_mb']) for c in holdout)}  of which LHC/6   sigma_pp(13 TeV)")
    for label, count, form, p in rows:
        chi = [float(np.sum(residuals(p, form, which) ** 2)) for which in (dev, holdout, lhc)]
        print(f"{label:62s} {count:4d}  {chi[0]:12.1f}  {chi[1]:10.1f}  {chi[2]:14.1f}   {float(form(p, 13000.0 ** 2, -1)):8.1f} mb")


if __name__ == "__main__":
    main()
