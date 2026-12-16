"""Checks of modules/radiation.py that need no data.  Run: python3 radiation_checks.py

1. The closed form of the angle-integrated Klein-Nishina cross-section equals the numerical integral of the
   differential formula, for E / m c^2 from 0.001 to 1000.
2. It tends to Thomson's 8 pi / 3 (in units of r_e^2) at low energy.
4. The hydrogen calculation (binding factor of the 1s state) tends to the free one at high energy.
3. The Compton edge plus the back-scattered photon is the incident energy, and the edge tends to
   E - m c^2 / 2 at high energy.
"""
import importlib.util
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "sdk" / "python"))
spec = importlib.util.spec_from_file_location("radiation", Path(__file__).resolve().parents[1] / "modules" / "radiation.py")
radiation = importlib.util.module_from_spec(spec)
spec.loader.exec_module(radiation)


def numerical(k, steps=400000):
    mu = np.linspace(-1.0, 1.0, steps + 1)
    ratio = 1.0 / (1.0 + k * (1.0 - mu))
    integrand = 0.5 * ratio ** 2 * (ratio + 1.0 / ratio - (1.0 - mu ** 2)) * 2.0 * math.pi
    return float(np.trapezoid(integrand, mu))


worst = 0.0
for k in (1e-4, 5e-4, 1e-3, 1.1e-3, 0.01, 0.1, 1.0, 10.0, 100.0, 1000.0):
    closed, integral = radiation.klein_nishina_total(k), numerical(k)
    worst = max(worst, abs(closed / integral - 1.0))
    print(f"k = {k:8g}: closed form {closed:.8f}, numerical {integral:.8f}")
assert worst < 1e-5, worst
assert abs(radiation.klein_nishina_total(1e-6) / (8 * math.pi / 3) - 1.0) < 1e-5
rest = 511.0
for energy in (100.0, 662.0, 1460.8, 1.0e6):
    back = radiation.scattered_photon_energy(energy, -1.0, rest)
    print(f"E = {energy:g}: back-scattered photon {back:.3f}, edge {energy - back:.3f}")
assert abs(radiation.scattered_photon_energy(1.0e9, -1.0, rest) - rest / 2.0) < 1e-3
# 4. The hydrogen calculation tends to the free-electron one at high energy and is below it at low energy.
for k in (0.02, 0.1, 1.0, 10.0):
    bound, free = radiation.klein_nishina_hydrogen(k, 137.035999), radiation.klein_nishina_total(k)
    print(f"k = {k:5g}: hydrogen / free = {bound / free:.5f}")
    assert bound <= free * (1 + 1e-6)
assert abs(radiation.klein_nishina_hydrogen(10.0, 137.035999) / radiation.klein_nishina_total(10.0) - 1.0) < 1e-4
print("ok; largest relative difference between closed form and integral:", worst)
