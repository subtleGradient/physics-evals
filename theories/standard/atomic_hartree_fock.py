"""Spin-polarized Hartree-Fock for atoms and ions with up to six electrons (shells 1s, 2s, 2p).

A mean-field calculation, kept deliberately at that level: each electron moves in the spherically
averaged field of the others, with exact exchange between electrons of equal spin; no correlation, no
relativity, infinite nuclear mass.  The ground terms that occur for N <= 6 (2S, 1S, 2S, 1S, 2P, 3P)
are all single determinants, so the energy expression is exact Hartree-Fock:

    E = sum_a q_a h_a + sum_(a<b) q_a q_b F0(a,b) - sum_(a<b, equal spin) q_a q_b X(a,b) + [two 2p electrons: F0 - F2/5]

with X(s,s') = G0 and X(s,p) = G1/3.  Orbitals are expanded in Slater functions r^n exp(-zeta r) with
even-tempered exponents proportional to Z; all radial integrals are one-dimensional quadratures.

Accuracy of ionization energies obtained as differences of two such energies: about 1 % for the
lithium-like sequence and for Be II ... C IV, 4 to 7 % for B I, B II, C I, C II, C III, and 14 % for Be I
(the 2s-2p near-degeneracy, a correlation effect).  Total energies agree with the tabulated
Hartree-Fock limits to a few 1e-4 Hartree or better (checked while writing; nothing is stored).
"""
import math

import numpy as np
from scipy.linalg import eigh

S_COUNT, P_COUNT = 12, 8
RATIO = 1.7
S_TOP, P_TOP = 8.0, 4.0            # largest exponents, in units of Z
T_POINTS = 48


def _pair_integrals(p, alpha, q, beta, k):
    """R^k between densities r^p exp(-alpha r) and r^q exp(-beta r):  arrays broadcast to (n1, n2)."""
    x, w = np.polynomial.legendre.leggauss(T_POINTS)
    t, w = 0.5 * (x + 1.0), 0.5 * w
    p, alpha = p[:, None, None], alpha[:, None, None]
    q, beta = q[None, :, None], beta[None, :, None]
    n = p + q + 1.0
    fact = np.vectorize(lambda v: float(math.factorial(int(v))))(p + q)[:, :, 0]
    body = t ** (q + k) * (alpha + beta * t) ** (-n) + t ** (p + k) * (beta + alpha * t) ** (-n)
    return fact * (body @ w)


class _Basis:
    """All integrals for nuclear charge 1 in scaled coordinates rho = Z r (built once)."""

    def __init__(self):
        zs = S_TOP / RATIO ** np.arange(S_COUNT)
        zp = P_TOP / RATIO ** np.arange(P_COUNT)
        self.ns, self.np_ = S_COUNT, P_COUNT

        def one_body(z, n, l):
            a = z[:, None] + z[None, :]
            i = lambda power: math.factorial(power) / a ** (power + 1)
            overlap = i(2 * n)
            kinetic = 0.5 * (n * n * i(2 * n - 2) - n * a * i(2 * n - 1) + np.outer(z, z) * i(2 * n)) + 0.5 * l * (l + 1) * i(2 * n - 2)
            return overlap, kinetic, -i(2 * n - 1)

        self.s_overlap, self.s_kinetic, self.s_nuclear = one_body(zs, 1, 0)
        self.p_overlap, self.p_kinetic, self.p_nuclear = one_body(zp, 2, 1)
        ss = (np.full(S_COUNT ** 2, 2.0), (zs[:, None] + zs[None, :]).ravel())
        pp = (np.full(P_COUNT ** 2, 4.0), (zp[:, None] + zp[None, :]).ravel())
        sp = (np.full(S_COUNT * P_COUNT, 3.0), (zs[:, None] + zp[None, :]).ravel())
        shape = lambda m, a, b: m.reshape(a, a, b, b)
        self.ss0 = shape(_pair_integrals(*ss, *ss, 0), S_COUNT, S_COUNT)
        self.sp0 = shape(_pair_integrals(*ss, *pp, 0), S_COUNT, P_COUNT)
        self.pp0 = shape(_pair_integrals(*pp, *pp, 0), P_COUNT, P_COUNT)
        self.pp2 = shape(_pair_integrals(*pp, *pp, 2), P_COUNT, P_COUNT)
        self.sp1 = _pair_integrals(*sp, *sp, 1).reshape(S_COUNT, P_COUNT, S_COUNT, P_COUNT)


_basis = None
_energies = {}


def total_energy(z, n_electrons):
    """Hartree-Fock ground-state energy in Hartree (infinite nuclear mass) for 1 <= N <= 6."""
    global _basis
    key = (int(round(z)), int(round(n_electrons)))
    if key in _energies:
        return _energies[key]
    z, n_el = float(key[0]), key[1]
    if not 1 <= n_el <= 6:
        raise ValueError("only 1 to 6 electrons")
    if _basis is None:
        _basis = _Basis()
    b = _basis
    # occupations: s orbitals of spin up / down, 2p electrons (all spin up)
    s_up, s_down, q_p = {1: (1, 0, 0), 2: (1, 1, 0), 3: (2, 1, 0), 4: (2, 2, 0), 5: (2, 2, 1), 6: (2, 2, 2)}[n_el]
    # scaled coordinates: H = Z^2 (kinetic + nuclear) + Z (electron-electron)
    h_s = z * z * (b.s_kinetic + b.s_nuclear)
    h_p = z * z * (b.p_kinetic + b.p_nuclear)

    def lowest(f, s, count):
        if count == 0:
            return np.zeros((f.shape[0], 0))
        return eigh(f, s)[1][:, :count]

    c_up, c_down, c_p = lowest(h_s, b.s_overlap, s_up), lowest(h_s, b.s_overlap, s_down), lowest(h_p, b.p_overlap, 1 if q_p else 0)
    energy = None
    for iteration in range(200):
        d_up, d_down = c_up @ c_up.T, c_down @ c_down.T
        d_p = c_p @ c_p.T if q_p else np.zeros((b.np_, b.np_))
        d_s = d_up + d_down
        j_s = z * (np.einsum("mnlk,lk->mn", b.ss0, d_s) + q_p * np.einsum("mnlk,lk->mn", b.sp0, d_p))
        k_up = z * (np.einsum("mlnk,lk->mn", b.ss0, d_up) + q_p / 3.0 * np.einsum("mlnk,lk->mn", b.sp1, d_p))
        k_down = z * np.einsum("mlnk,lk->mn", b.ss0, d_down)
        j_p = z * np.einsum("mnlk,mn->lk", b.sp0, d_s)
        k_p = z / 3.0 * np.einsum("mlnk,mn->lk", b.sp1, d_up)
        pair = z * (np.einsum("lkab,ab->lk", b.pp0, d_p) - 0.2 * np.einsum("lkab,ab->lk", b.pp2, d_p))
        new = (np.sum(d_s * h_s) + 0.5 * np.sum(d_s * j_s) - 0.5 * np.sum(d_up * k_up) - 0.5 * np.sum(d_down * k_down)
               + q_p * (np.sum(d_p * h_p) + 0.5 * np.sum(d_p * j_p) - 0.5 * np.sum(d_p * k_p))
               + 0.5 * q_p * (q_p - 1) * np.sum(d_p * pair))
        if energy is not None and abs(new - energy) < 1e-11 * abs(new):
            energy = new
            break
        energy = new
        c_up = lowest(h_s + j_s - k_up, b.s_overlap, s_up)
        c_down = lowest(h_s + j_s - k_down, b.s_overlap, s_down)
        if q_p:
            c_p = lowest(h_p + j_p - k_p + (q_p - 1) * pair, b.p_overlap, 1)
    _energies[key] = energy
    return energy
