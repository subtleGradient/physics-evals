"""Cosmology adapters: observables from the expansion history.

Assumption shared by the distance adapters, stated once: the theory's universe
has a Friedmann-Lemaitre-Robertson-Walker metric (homogeneous, isotropic, one
cosmic time), light follows its null geodesics, and photon number is conserved
(so d_L = (1+z)^2 d_A, the Etherington relation).  Then everything follows from
E(z) = H(z)/H0, the curvature Omega_k, and at most two numbers (H0, r_d):

    chi(z)  = integral_0^z dz'/E(z')                       comoving distance in units of c/H0
    D_M(z)  = sinh(sqrt(Omega_k) chi)/sqrt(Omega_k)        (sin for Omega_k < 0, chi for 0)
    d_L     = (1 + z_hel) D_M(z_cmb)
    D_H(z)  = 1/E(z)

A theory with a different distance law answers the observable capability
itself; a direct answer always takes precedence over an adapter.

Numerics: chi is the antiderivative of a cubic spline through (1+z)/E on a
uniform grid in ln(1+z).  For a smooth E the error is far below any data
uncertainty (relative 1e-8 for LambdaCDM to z = 3 with the grid used here).
"""
from __future__ import annotations

import numpy as np
from scipy.interpolate import CubicSpline

from . import adapter

GRID = 384          # nodes in ln(1+z); fixed so that results do not depend on the eval


def _chi_and_E(ask, z):
    """Comoving distance chi (units of c/H0) and E at the redshifts z (any shape)."""
    z = np.atleast_1d(np.asarray(z, dtype=float))
    flat = z.ravel()
    top = float(np.max(flat)) if flat.size else 0.0
    if not np.isfinite(top) or top <= 0.0 or np.min(flat) <= -1.0:
        nan = np.full(z.shape, np.nan)
        return nan, nan
    u = np.linspace(0.0, np.log1p(top), GRID)
    nodes = np.expm1(u)
    E = np.asarray(ask("cosmology.expansion_rate", z=np.concatenate([nodes, flat]))["E"], dtype=float)
    E_nodes, E_z = E[:GRID], E[GRID:]
    if not (np.all(np.isfinite(E_nodes)) and np.all(E_nodes > 0.0)):
        nan = np.full(z.shape, np.nan)
        return nan, E_z.reshape(z.shape)
    integrand = np.exp(u) / E_nodes                       # dz/E = e^u du / E
    chi = CubicSpline(u, integrand).antiderivative()(np.log1p(flat))
    return chi.reshape(z.shape), E_z.reshape(z.shape)


def _transverse(chi, omega_k):
    """D_M in units of c/H0 from chi and the curvature."""
    if abs(omega_k) < 1.0e-12:
        return chi
    root = np.sqrt(abs(omega_k))
    return np.sinh(root * chi) / root if omega_k > 0.0 else np.sin(root * chi) / root


@adapter(provides="cosmology.distance_modulus",
         requires=["cosmology.expansion_rate", "cosmology.curvature"],
         assumes="FLRW metric, null geodesics, photon number conservation (d_L = (1+z_hel) D_M(z_cmb))")
def distance_modulus(ask, const, z_cmb, z_hel):
    chi, _ = _chi_and_E(ask, z_cmb)
    d_m = _transverse(chi, ask("cosmology.curvature")["Omega_k"])
    with np.errstate(divide="ignore", invalid="ignore"):
        return {"mu": 5.0 * np.log10((1.0 + np.asarray(z_hel, dtype=float)) * d_m)}


@adapter(provides="cosmology.bao_ruler",
         requires=["cosmology.hubble_constant", "cosmology.sound_horizon"],
         assumes="none: a product of two of the theory's own numbers")
def bao_ruler(ask, const):
    return {"H0_rd_over_c": ask("cosmology.hubble_constant")["H0"] * ask("cosmology.sound_horizon")["r_d"] / const["c"]}


@adapter(provides="cosmology.bao",
         requires=["cosmology.expansion_rate", "cosmology.curvature", "cosmology.bao_ruler"],
         assumes="FLRW metric, null geodesics; the BAO feature is a comoving ruler of fixed length r_d")
def bao(ask, const, z):
    z = np.asarray(z, dtype=float)
    chi, E = _chi_and_E(ask, z)
    d_m = _transverse(chi, ask("cosmology.curvature")["Omega_k"])
    ruler = ask("cosmology.bao_ruler")["H0_rd_over_c"]
    with np.errstate(divide="ignore", invalid="ignore"):
        d_h = 1.0 / E
        d_v = np.cbrt(z * d_m * d_m * d_h)
        return {"DM_over_rd": d_m / ruler, "DH_over_rd": d_h / ruler, "DV_over_rd": d_v / ruler}


@adapter(provides="cosmology.hubble_rate",
         requires=["cosmology.expansion_rate", "cosmology.hubble_constant"],
         assumes="cosmic time is the proper time of the galaxies whose ages are compared (comoving clocks)")
def hubble_rate(ask, const, z):
    E = np.asarray(ask("cosmology.expansion_rate", z=np.asarray(z, dtype=float))["E"], dtype=float)
    return {"H": E * ask("cosmology.hubble_constant")["H0"]}
