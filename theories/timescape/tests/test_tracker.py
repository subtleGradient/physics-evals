"""Checks of the transcription of Dam, Heinesen and Wiltshire 2017, Appendix A, against each other.

    python3 theories/timescape/tests/test_tracker.py

1. z(t0) = 0.   2. The closed form (A5) against direct quadrature of (A4).
3. The slope of the distance modulus at z -> 0 against the printed Taylor coefficient of (A13):
   mu = mu0(z) + (5/ln 10) (24 f^4 - 23 f^3 + 99 f^2 + 8) / (2 (4 f^2 + f + 4)^2) z + ...
4. H(z) against -(1+z)^-1 dz/dtau computed by finite differences from (A6), (A8).
"""
import math
import sys
from pathlib import Path

import numpy as np
from scipy import integrate

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "sdk" / "python"), str(Path(__file__).resolve().parents[1] / "modules")]
import cosmology  # noqa: E402

for f in (0.5, 0.695, 0.778, 0.9):
    tr = cosmology.Tracker(f)
    assert abs(tr.redshift(tr.t0)) < 1e-12
    for z in (0.01, 0.5, 1.0, 3.0):
        t = float(tr.time(z))
        direct = integrate.quad(lambda s: 2 / ((2 + tr.void_fraction(s)) * s ** (2 / 3)), t, tr.t0, epsabs=1e-13, epsrel=1e-13)[0]
        assert abs(direct - (tr.primitive(tr.t0) - tr.primitive(t))) < 1e-10, (f, z)
    z = 1e-3
    mu = 5 * math.log10((1 + z) ** 2 * float(tr.angular_distance(z)) / z)
    slope = mu / z
    printed = 5 / math.log(10) * (24 * f ** 4 - 23 * f ** 3 + 99 * f ** 2 + 8) / (2 * (4 * f * f + f + 4) ** 2)
    assert abs(slope - printed) < 5e-3 * abs(printed) + 2e-3, (f, slope, printed)
    # wall time tau(t), (A8) in units of 1/Hbar0
    tau = lambda s: 2 * s / 3 + 2 * (1 - f) * (2 + f) / (27 * f) * math.log(1 + 9 * f * s / (2 * (1 - f) * (2 + f)))  # noqa: E731
    for z in (0.2, 1.0, 2.0):
        t = float(tr.time(z))
        h = 1e-5 * t
        rate = -(float(tr.redshift(t + h)) - float(tr.redshift(t - h))) / (tau(t + h) - tau(t - h)) / (1 + z)
        assert abs(rate / tr.dressed_over_bare - float(tr.hubble(z))) < 1e-6, (f, z)
    print(f"f_v0 = {f}: ok   (slope of mu - mu0 at z=0: {slope:.4f}, printed {printed:.4f})")
