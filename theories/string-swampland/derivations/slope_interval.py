#!/usr/bin/env python3
"""The minimum and the interval of the slope from the scan printed in fit_cosmology.out (a cubic spline through it).

    python3 theories/string-swampland/derivations/slope_interval.py
"""
import re
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, minimize_scalar

text = (Path(__file__).resolve().parent / "fit_cosmology.out").read_text()
rows = [(float(a), float(b)) for a, b in re.findall(r"slope = ([0-9.]+)\s+Omega_m = [0-9.]+\s+H0 = [0-9.]+\s+chi2 =\s+([0-9.]+)", text)]
slopes, chi2 = map(np.array, zip(*rows))
curve = CubicSpline(slopes, chi2)
best = minimize_scalar(curve, bounds=(0.5, 1.0), method="bounded")
print(f"minimum of the scan: slope = {best.x:.3f}, chi2 = {best.fun:.2f}")
print(f"chi2(slope 0, flat Lambda-CDM) - minimum = {chi2[0] - best.fun:.2f}  ({np.sqrt(chi2[0] - best.fun):.1f} sigma for one parameter)")
for rise, label in ((1.0, "68%"), (3.84, "95%")):
    low = brentq(lambda x: curve(x) - best.fun - rise, 0.0, best.x) if chi2[0] - best.fun > rise else 0.0
    high = brentq(lambda x: curve(x) - best.fun - rise, best.x, slopes[-1])
    print(f"chi2 within {rise} of the minimum ({label}): {low:.2f} < slope < {high:.2f}")
nec = np.sqrt(1.5)
print(f"slope sqrt(3/2): chi2 - minimum = {curve(nec) - best.fun:.1f}, chi2 - chi2(Lambda-CDM) = {curve(nec) - chi2[0]:.1f}")
