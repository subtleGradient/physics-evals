#!/usr/bin/env python3
"""Checks of the helium calculation in theories/standard-model/modules/optics.py.  Owner: pk-optics2.

    python3 theories/standard-model/derivations/helium_polarizability_check.py

Prints the ground energy, the static polarizability, the sum of oscillator strengths (Thomas-Reiche-Kuhn:
exactly 2 for two electrons) and the polarizability at two ultraviolet frequencies, for the basis the module
uses and for smaller and larger ones, and for neighbouring exponents.  The accepted non-relativistic values
quoted for comparison (-2.903724 hartree; 1.38319 a0^3) are from memory and enter nothing.
Also prints the same quantities with the repulsion of the electrons switched off, where the exact answers
are known in closed form: energy -Z^2 = -4 hartree and static polarizability 2 x 4.5 / Z^4 = 0.5625 a0^3.
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "standard-model" / "modules"))
import optics  # noqa: E402


def row(label):
    energy, gaps, dipoles = optics.two_electron_atom(2.0)
    print(f"{label:34s} E0 {energy:.6f}  alpha(0) {optics.polarizability_au(gaps, dipoles, 0.0):.5f}"
          f"  alpha(0.16) {optics.polarizability_au(gaps, dipoles, 0.16):.5f}  alpha(0.27) {optics.polarizability_au(gaps, dipoles, 0.27):.5f}"
          f"  sum f {float(np.sum(2.0 * gaps * dipoles ** 2)):.5f}  first pseudo-state at {gaps.min():.4f}")


def with_settings(omega_s, zeta_s, omega_p, zeta_p):
    optics._CACHE.clear()
    optics.OMEGA_S, optics.ZETA_S, optics.OMEGA_P, optics.ZETA_P = omega_s, zeta_s, omega_p, zeta_p


if __name__ == "__main__":
    default = (optics.OMEGA_S, optics.ZETA_S, optics.OMEGA_P, optics.ZETA_P)
    row(f"module settings {default}")
    for settings in [(4, 2.0, 3, 1.6), (5, 2.0, 4, 1.6), (6, 2.0, 5, 1.6), (6, 2.0, 6, 1.8), (6, 1.8, 5, 1.6), (6, 2.2, 5, 1.6), (6, 2.0, 5, 1.4), (6, 2.0, 5, 1.8)]:
        with_settings(*settings)
        row(str(settings))
    with_settings(*default)
    energy, gaps, dipoles = optics.two_electron_atom(2.0, repulsion=0.0)
    print(f"no repulsion (exact: -4, 0.5625)    E0 {energy:.6f}  alpha(0) {optics.polarizability_au(gaps, dipoles, 0.0):.5f}"
          f"  sum f {float(np.sum(2.0 * gaps * dipoles ** 2)):.5f}")
