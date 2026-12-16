"""Checks of modules/galaxies.py.

    python3 theories/mog-stvg/tests/test_lensing.py

1. A point mass with no enhancement gives 4 G DeltaSigma / g_N = 4/pi.
2. Far beyond r0 the ratio tends to (1 + sqrt(M0/M)) 4/pi: Newton's law with G_inf.
3. The closed-form slope used in lensing_ratio agrees with direct quadrature of the projection integrals.
4. yukawa_shape(x) -> x^2/2 at small x and -> 1 at large x.
"""
import math
import sys
from pathlib import Path

import numpy as np
from scipy import integrate

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "sdk" / "python"), str(Path(__file__).resolve().parents[1] / "modules")]
import galaxies as mog  # noqa: E402

x = np.array([0.05, 0.3, 1.0, 3.0, 10.0, 40.0])
assert np.allclose(mog.lensing_ratio(x, np.zeros_like(x)), 4 / math.pi, rtol=1e-12)
k = 5.0
assert abs(mog.lensing_ratio(np.array([60.0]), np.array([k]))[0] - (1 + k) * 4 / math.pi) < 1e-6
for radius in (0.3, 1.0, 3.0):
    slope = lambda r: k * r * math.exp(-r)                                  # noqa: E731
    projected = 1 + k * float(mog.yukawa_shape(radius)) + integrate.quad(lambda r: slope(r) * (1 - math.sqrt(1 - (radius / r) ** 2)), radius, np.inf)[0]
    column = 0.5 * radius ** 2 * integrate.quad(lambda r: slope(r) / (r * math.sqrt(r * r - radius * radius)), radius, np.inf)[0]
    direct = 4 / math.pi * (projected - column)
    assert abs(mog.lensing_ratio(np.array([radius]), np.array([k]))[0] / direct - 1) < 1e-6, radius
assert abs(float(mog.yukawa_shape(1e-4)) / 5e-9 - 1) < 1e-3 and abs(float(mog.yukawa_shape(50.0)) - 1) < 1e-12
print("ok")
