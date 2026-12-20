#!/usr/bin/env python3
"""Checks of modules/stars.py that need no measurement.  Not part of the theory.

    python3 theories/stellar-structure/derivations/stars_checks.py > theories/stellar-structure/derivations/stars_checks.txt

1. The limiting mass, against the closed form  M_Ch = (sqrt(3 pi)/2) w3 (hbar c / G)^(3/2) / (mu_e m_u)^2,
   where w3 = -xi^2 theta'(xi) at the first zero of the Lane-Emden function of index 3, integrated here.
2. The low-mass end, against the polytrope of index 3/2 with the non-relativistic degenerate pressure
   P = K rho^(5/3), K = (3 pi^2)^(2/3) hbar^2 / (5 m_e (mu_e m_u)^(5/3)):
   R M^(1/3) = (5 K / (8 pi G)) xi_1 (4 pi w_3/2)^(1/3), with xi_1 and w_3/2 integrated here; and the slope -1/3.
3. The relation between, as a table (for the reader; nothing is compared with a measured star).
The unit test evals/cross/tests/test_chandrasekhar.py asserts the same numbers with tolerances.
"""
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "stellar-structure" / "modules"))

import stars  # noqa: E402
from harness.constants import CONSTANTS  # noqa: E402

constants = {name: CONSTANTS[name][0] for name in ("G", "hbar", "c", "m_e", "m_u", "GM_sun", "R_sun")}
M_SUN = constants["GM_sun"] / constants["G"]


def lane_emden(index, step=1e-4):
    """(first zero xi_1, -xi_1^2 theta'(xi_1)) of theta'' + 2 theta'/xi + theta^n = 0, theta(0) = 1, by RK4."""
    def rhs(xi, theta, phi):            # phi = -xi^2 theta'
        return -phi / (xi * xi), xi * xi * max(theta, 0.0) ** index
    xi = step
    theta, phi = 1.0 - xi * xi / 6.0, xi ** 3 / 3.0
    while True:
        a1, b1 = rhs(xi, theta, phi)
        a2, b2 = rhs(xi + step / 2, theta + step * a1 / 2, phi + step * b1 / 2)
        a3, b3 = rhs(xi + step / 2, theta + step * a2 / 2, phi + step * b2 / 2)
        a4, b4 = rhs(xi + step, theta + step * a3, phi + step * b3)
        new_theta = theta + step * (a1 + 2 * a2 + 2 * a3 + a4) / 6
        if new_theta <= 0.0:
            return xi + theta * xi * xi / phi, phi
        xi, theta, phi = xi + step, new_theta, phi + step * (b1 + 2 * b2 + 2 * b3 + b4) / 6


def limiting_mass_closed_form_msun(mu_e):
    _, w3 = lane_emden(3.0)
    return (math.sqrt(3.0 * math.pi) / 2.0 * w3 * (constants["hbar"] * constants["c"] / constants["G"]) ** 1.5
            / (mu_e * constants["m_u"]) ** 2 / M_SUN)


def low_mass_coefficient_closed_form(mu_e):
    """R M^(1/3) of the n = 3/2 polytrope, in R_sun M_sun^(1/3)."""
    xi1, w = lane_emden(1.5)
    k = (3.0 * math.pi ** 2) ** (2.0 / 3.0) * constants["hbar"] ** 2 / (5.0 * constants["m_e"] * (mu_e * constants["m_u"]) ** (5.0 / 3.0))
    si = 5.0 * k / (8.0 * math.pi * constants["G"]) * xi1 * (4.0 * math.pi * w) ** (1.0 / 3.0)
    return si / constants["R_sun"] / M_SUN ** (1.0 / 3.0)


def checks(mu_e=2.0):
    low, lower = 1e-4, 5e-5
    r_low, r_lower = (stars.cold_radius_rsun(mass, mu_e, constants) for mass in (low, lower))
    limit = stars.limiting_mass_msun(mu_e, constants)
    return {
        "limiting_mass_module_msun": limit,
        "limiting_mass_closed_form_msun": limiting_mass_closed_form_msun(mu_e),
        "limiting_mass_times_mu_e_squared": limit * mu_e ** 2,
        "radius_at_0.999_of_limit_rsun": stars.cold_radius_rsun(0.999 * limit, mu_e, constants),
        "radius_at_0.999999_of_limit_rsun": stars.cold_radius_rsun(0.999999 * limit, mu_e, constants),
        "low_mass_slope_dlnR_dlnM": math.log(r_low / r_lower) / math.log(low / lower),
        "low_mass_coefficient_module": r_low * low ** (1.0 / 3.0),
        "low_mass_coefficient_closed_form": low_mass_coefficient_closed_form(mu_e),
    }


if __name__ == "__main__":
    print("Checks of theories/stellar-structure/modules/stars.py; no measured star enters.  mu_e = 2.")
    for name, value in checks().items():
        print(f"  {name:40s} {value:.6g}")
    print("\nZero-temperature relation, mu_e = 2 (mass in M_sun, radius in R_sun, d ln R / d ln M):")
    for tenths in range(1, 15):
        mass = tenths / 10.0
        radius = stars.cold_radius_rsun(mass, 2.0, constants)
        above = stars.cold_radius_rsun(mass * 1.001, 2.0, constants)
        print(f"  {mass:4.1f}  {radius:.5f}  {math.log(above / radius) / math.log(1.001):+.3f}")
    print("\nLimiting mass against composition: M_limit * mu_e^2 is the same for every mu_e:")
    for mu_e in (1.0, 2.0, 56.0 / 26.0):
        print(f"  mu_e = {mu_e:.4f}   M_limit = {stars.limiting_mass_msun(mu_e, constants):.4f} M_sun   M_limit mu_e^2 = {stars.limiting_mass_msun(mu_e, constants) * mu_e ** 2:.4f}")
