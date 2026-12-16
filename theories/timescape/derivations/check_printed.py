"""Reproduce two numbers printed in Dam, Heinesen and Wiltshire (arXiv:1706.07236, p.3, caption of Fig. 1):

    "The best-fitting parameters of Table 2 are assumed: Omega_M0 = 0.365 for spatially flat LCDM and
     f_v0 = 0.778 for timescape.  For redshifts z < 0.927 over which mu_TS(z) < mu_LCDM(z), the maximum
     difference between the LCDM and timescape distance moduli is mu_LCDM(z) - mu_TS(z) = 0.031 at z = 0.372."

Run from the repository root:  python3 theories/timescape/derivations/check_printed.py
"""
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[2] / "sdk" / "python"), str(HERE.parent / "modules")]
import cosmology as timescape          # noqa: E402
from pe_cosmology import Background    # noqa: E402

F_V0, OMEGA_M = 0.778, 0.365
z = np.linspace(0.01, 1.5, 1491)
mu_ts = 5 * np.log10((1 + z) ** 2 * timescape.angular_distance(z, F_V0))
lcdm = Background(lambda x: np.sqrt(OMEGA_M * (1 + x) ** 3 + 1 - OMEGA_M))
mu_lcdm = 5 * np.log10((1 + z) * lcdm.transverse_distance(z))
difference = mu_lcdm - mu_ts
peak = int(np.argmax(difference))
crossing = z[np.where(np.diff(np.sign(difference)))[0]]
print(f"maximum of mu_LCDM - mu_TS: {difference[peak]:.4f} mag at z = {z[peak]:.3f}   (printed: 0.031 at z = 0.372)")
print(f"sign change at z = {crossing}   (printed: 0.927)")
print(f"low-z check, d_L H0/c at z = 0.01: {(1.01) ** 2 * timescape.angular_distance([0.01], F_V0)[0]:.6f} (Hubble law: about 0.01)")
