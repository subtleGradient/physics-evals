#!/usr/bin/env python3
"""The threshold of step L2: the charge excess per hydrogen atom at which electric repulsion equals
gravitational attraction.  Not readable at run time.

    python3 theories/lyttleton-bondi-1959/derivations/threshold.py
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from harness.constants import CONSTANTS  # noqa: E402

G, e, eps0 = (CONSTANTS[name][0] for name in ("G", "e", "epsilon_0"))
m_hydrogen = CONSTANTS["m_p"][0] + CONSTANTS["m_e"][0]
threshold = m_hydrogen * math.sqrt(4 * math.pi * eps0 * G) / e
print(f"y_c = m_H sqrt(4 pi epsilon_0 G) / e = {threshold:.3e}")
print(f"the row's y = 2e-18 is {2e-18 / threshold:.2f} times the threshold")
print(f"charge of SF6 (146 nucleons) at the threshold: {146 * threshold / 1e-21:.3e} x 1e-21 e; at y = 2e-18: {146 * 2e-18 / 1e-21:.3e}")
