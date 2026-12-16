"""Check modules/solar_quadrupole.py against numbers printed in Hees et al. 2016 (arXiv:1510.01369).

Table B1, p.13, row nu-hat_1 (this row's function): the magnitude of q at eta = 1, 1.25, 1.5, 1.75, 2, 2.25 is
0.095, 0.13, 0.16, 0.19, 0.22, 0.25.  Table 2, p.8, same row: a0 = 1.48e-10 m/s^2; eta = 1.30, -q = 0.131,
Q2 = 31e-27 s^-2 (g_e = 1.9e-10) and eta = 1.60, -q = 0.175, Q2 = 41e-27 s^-2 (g_e = 2.4e-10).
Run from the repository root: python3 theories/mond/derivations/check_solar_quadrupole.py
"""
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "sdk" / "python"), str(ROOT / "theories" / "mond" / "modules")]
import galaxies  # noqa: E402

sys.modules["theory_module_galaxies"] = galaxies       # the name under which the SDK loads it
import solar_quadrupole as sq  # noqa: E402

GM_SUN = 1.3271244e20
worst = 0.0
for eta, printed in zip((1.0, 1.25, 1.5, 1.75, 2.0, 2.25), (0.095, 0.13, 0.16, 0.19, 0.22, 0.25)):
    value = -sq.q_of_eta(eta)
    worst = max(worst, abs(value / printed - 1.0))
    print(f"eta = {eta:5.2f}   -q = {value:.4f}   printed {printed}")
for field, a0, printed_q, printed_q2 in ((1.9e-10, 1.48e-10, 0.131, 31e-27), (2.4e-10, 1.48e-10, 0.175, 41e-27)):
    value = -sq.q_of_eta(field / a0)
    q2 = 1.5 * value * a0 ** 1.5 / math.sqrt(GM_SUN)
    worst = max(worst, abs(value / printed_q - 1.0))
    print(f"g_e = {field:g}, a0 = {a0:g}: eta = {field / a0:.3f}   -q = {value:.4f} (printed {printed_q} at the rounded eta)   Q2 = {q2:.3g} s^-2 (printed {printed_q2:g})")
print(f"largest relative difference from a printed q: {worst:.3f}")
