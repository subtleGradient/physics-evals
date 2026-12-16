#!/usr/bin/env python3
"""Print the binding energies the hydrino claim assigns to hydrogen: W_q = W_1 / q^2, q = 1/p.

    python3 derivations/hydrino_table.py      (from theories/hydrino-gutcp)

Uses the harness's constants (alpha, m_e, m_p, c, e); nothing is typed here.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from harness.constants import CONSTANTS  # noqa: E402

value = {name: entry[0] for name, entry in CONSTANTS.items()}
reduced = value["m_e"] * value["m_p"] / (value["m_e"] + value["m_p"])
w1 = reduced * (value["c"] * value["alpha"]) ** 2 / 2 / value["e"]
lowest = int(1 / value["alpha"])
print(f"W_1 = {w1:.4f} eV (Bohr, reduced mass)")
for p in (2, 3, 4, 5, 10, lowest):
    print(f"q = 1/{p:<4d} binding energy {w1 * p * p:12.2f} eV   released from n = 1: {w1 * (p * p - 1):12.2f} eV")
print(f"lowest state allowed by v <= c: p = {lowest} (speed p alpha c on a Bohr orbit of radius a_H / p)")
