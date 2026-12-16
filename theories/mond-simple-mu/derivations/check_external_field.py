"""Check the borrowed quadrupole integral with a slowly decaying interpolating function, and print this row's values.

Hees et al. 2016 (arXiv:1510.01369), Eq. (5a), p.3: nu_alpha(y) = [(1 + sqrt(1 + 4 y^-alpha)) / 2]^(1/alpha); nu_1 is
the simple function of this row.  Table B1, p.13, prints -q for nu_2 at eta = 1, 1.25, 1.5, 1.75, 2, 2.25:
0.088, 0.10, 0.11, 0.12, 0.12, 0.12 (two digits).  The tables print no row for nu_1.
Run from the repository root: python3 theories/mond-simple-mu/derivations/check_external_field.py
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "sdk" / "python"), str(ROOT / "theories" / "mond" / "modules")]
import solar_quadrupole as sq  # noqa: E402
import external_field as ef  # noqa: E402


def family(alpha):
    return lambda y: (0.5 * (1.0 + np.sqrt(1.0 + 4.0 * np.asarray(y, dtype=float) ** -alpha))) ** (1.0 / alpha)


worst = 0.0
for eta, printed in zip((1.0, 1.25, 1.5, 1.75, 2.0, 2.25), (0.088, 0.10, 0.11, 0.12, 0.12, 0.12)):
    value = -sq.q_of_eta(eta, family(2))
    worst = max(worst, abs(value / printed - 1.0))
    print(f"nu_2  eta = {eta:5.2f}   -q = {value:.4f}   printed {printed}")
print(f"largest relative difference from a printed q of nu_2: {worst:.3f} (the print has two digits)")
A0, GM_SUN = 1.1e-10, 1.3271244e20
for field in (1.9e-10, 2.4e-10):
    q = -sq.q_of_eta(field / A0, family(1))
    print(f"nu_1 (this row), a0 = {A0:g}, g_e = {field:g}: -q = {q:.4f}   Q2 = {1.5 * q * A0 ** 1.5 / np.sqrt(GM_SUN):.3g} s^-2")
external = ef.newtonian_equivalent(1.785, family(1))
print(f"nu_1: g_Ne / a0 at g_e = 1.785 a0: {external:.3f} (Banik et al. 2024, p.12, print 1.144)")
print(f"nu_1: boost of a binary deep in that field: {ef.boost(0.01785, external, family(1)):.4f} (Banik et al. 2024, Table 4, QUMOND, print 1.4228)")
