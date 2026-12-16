#!/usr/bin/env python3
"""WITHDRAWN FORM (kept as the record of what P5 said up to 0.4; see 09_what_holds_the_dark_component.py).

Check numerically: one conserved fluid near equilibrium is Lambda plus pressureless matter.

Postulate P5: the medium's excitations have a pressure P(X), X the squared
gradient of a phase with a shift symmetry, and P'(X0) = 0 at equilibrium.
Expand about the equilibrium, P = P0 + P2 (X - X0)^2  (Scherrer 2004).  With
X = X0 (1 + eps):

    conservation of the elements:   P'(X) sqrt(X) a^3 = const   =>  eps sqrt(1 + eps) = eps1 / a^3
    energy density:                 rho = 2 X P' - P = -P0 + P2 X0^2 (4 eps + 3 eps^2)
    pressure:                       p = P0 + P2 X0^2 eps^2
    sound speed:                    cs^2 = P' / (P' + 2 X P'') = eps / (2 + 3 eps)

This script solves for eps(a) and verifies that, for small eps1,
  (1) rho(a) - rho(infinity) scales as a^-3 (pressureless matter) with relative error O(eps),
  (2) the expansion rate E(z) equals that of flat Lambda-CDM to better than the
      tolerance used by the cosmology evals, for the bound on eps1 required by (3),
  (3) the excitation behaves as matter back to redshift z_eq only if eps1 << (1+z_eq)^-3.
"""
import numpy as np
from scipy.optimize import brentq


def eps_of_a(a, eps1):
    target = eps1 / a ** 3
    upper = max(1.0, target ** (2.0 / 3.0)) * 2.0 + 1.0
    return brentq(lambda value: value * np.sqrt(1.0 + value) - target, 0.0, upper, xtol=target * 1e-13, rtol=1e-14)


def densities(a, eps1, matter_fraction):
    """rho and p in units of today's total density, normalised so that the matter-like part is matter_fraction today."""
    eps_now = eps_of_a(1.0, eps1)
    scale = matter_fraction / (4.0 * eps_now + 3.0 * eps_now ** 2)       # P2 X0^2
    eps = eps_of_a(a, eps1)
    rho = (1.0 - matter_fraction) + scale * (4.0 * eps + 3.0 * eps ** 2)
    pressure = -(1.0 - matter_fraction) + scale * eps ** 2
    return rho, pressure, eps / (2.0 + 3.0 * eps)


matter_fraction = 0.3
for eps1 in (1e-6, 1e-12, 1e-18):
    worst = 0.0
    for z in np.linspace(0.0, 3.0, 61):
        a = 1.0 / (1.0 + z)
        rho, _, _ = densities(a, eps1, matter_fraction)
        lcdm = (1.0 - matter_fraction) + matter_fraction * (1.0 + z) ** 3
        worst = max(worst, abs(np.sqrt(rho / lcdm) - 1.0))
    _, _, sound_now = densities(1.0, eps1, matter_fraction)
    rho_eq, p_eq, _ = densities(1.0 / 3400.0, eps1, matter_fraction)
    print(f"eps1 = {eps1:7.0e}:  max |E/E_LCDM - 1| for z<3 = {worst:.1e};  cs^2 today = {sound_now:.1e};  w at z=3400 = {p_eq / rho_eq:+.2e}")
    assert worst < 40.0 * eps1 + 1e-15

# (3): with eps1 as large as (1+z_eq)^-3 the fluid is radiation-like at equality, not matter-like.
rho, pressure, _ = densities(1.0 / 3400.0, 3400.0 ** -3 * 30.0, matter_fraction)
assert pressure / rho > 0.2
print("verified: for eps1 << (1+z_eq)^-3 the single fluid is Lambda + pressureless matter; E(z) is flat Lambda-CDM")
