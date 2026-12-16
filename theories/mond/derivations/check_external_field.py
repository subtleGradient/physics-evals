"""Check modules/external_field.py against numbers printed in Banik et al. 2024 (arXiv:2311.03436).

p.12: g_e = 1.785 a0 and, for the simple interpolating function, g_Ne = 1.144 a0.
Table 4, p.35 (QUMOND): eta = 1.4228 (simple), 1.3692 (MLS, this row's function), at a0 = 1.2e-10 m/s^2.
Run from the repository root: python3 theories/mond/derivations/check_external_field.py
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "sdk" / "python"), str(ROOT / "theories" / "mond" / "modules")]
import galaxies  # noqa: E402

sys.modules["theory_module_galaxies"] = galaxies       # the name under which the SDK loads it
import external_field as ef  # noqa: E402


def simple(y):
    return 0.5 + np.sqrt(0.25 + 1.0 / y)


FIELD = 1.785                     # g_e / a0, p.12
for name, function, printed in (("simple", simple, 1.4228), ("MLS", ef.nu, 1.3692)):
    external = ef.newtonian_equivalent(FIELD, function)
    limit = ef.boost(external / 1e3, external, function)
    print(f"{name:7s} g_Ne/a0 = {external:.4f}   eta in the external-field-dominated limit = {limit:.4f}   printed {printed}")
    assert abs(limit - printed) < 2e-3, (name, limit)
assert abs(ef.newtonian_equivalent(FIELD, simple) - 1.144) < 1e-3
for ratio in (100.0, 1.0, 0.01):
    external = ef.newtonian_equivalent(FIELD, ef.nu)
    print(f"MLS, g_Ni = {ratio:g} g_Ne: eta = {ef.boost(ratio * external, external, ef.nu):.4f}   isolated law would give {float(ef.nu(ratio * external)):.4f}")
