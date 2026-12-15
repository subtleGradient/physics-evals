#!/usr/bin/env python3
"""Check of the power-law cosmological solution used for gravity.constant_drift.

Brans-Dicke equations for a spatially flat Friedmann universe filled with pressureless matter
(units 8 pi = c = 1 absorbed in rho).  They are written here from memory of their standard form;
no source on this machine prints them, and the gravity.constant_drift observable that rests on
them is declared 'postulated':

    (1)  phi'' + 3 H phi' = rho / (2 omega + 3)
    (2)  H^2 = rho / (3 phi) - H phi'/phi + (omega/6) (phi'/phi)^2

Ansatz a ~ t^p, phi = phi0 t^q, rho = rho0 t^(-3p).  The script verifies that
p = (2 omega + 2)/(3 omega + 4), q = 2/(3 omega + 4) solves both for every omega, and prints
G-dot/G = -q/t = -(q/p) H = -H/(1 + omega).

    python3 theories/brans-dicke/derivations/bd_cosmology.py
"""
import sympy as sp

t, w, phi0 = sp.symbols("t omega phi0", positive=True)
p = (2 * w + 2) / (3 * w + 4)
q = 2 / (3 * w + 4)
phi = phi0 * t ** q
H = p / t
rho = sp.simplify((sp.diff(phi, t, 2) + 3 * H * sp.diff(phi, t)) * (2 * w + 3))      # (1) solved for rho
assert sp.simplify(sp.diff(sp.log(rho), t) + 3 * H) == 0, "rho does not dilute as a^-3"
residual = sp.simplify(H ** 2 - rho / (3 * phi) + H * sp.diff(phi, t) / phi - w / 6 * (sp.diff(phi, t) / phi) ** 2)
assert residual == 0, residual
print("power-law solution verified for all omega")
print("G-dot/G in units of H:", sp.simplify(-(sp.diff(phi, t) / phi) / H))
