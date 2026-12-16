"""P10 (postulated): the non-relativistic Schroedinger equation of two electrons, with Pauli's exchange rule.

This is textbook quantum mechanics, not a consequence of P1-P7: a wave function in the six-dimensional
space of the two positions, Coulomb repulsion between the electrons, symmetric under exchange for a
singlet and antisymmetric for a triplet.  The methods are the standard ones (Hylleraas 1929; Heisenberg
1926 for first-order penetration and exchange; the Rydberg-Ritz quantum defect) and are the same
algorithms as theories/status-quo/modules/atomic_twoelectron.py, written again here and stopped at the
non-relativistic order: no Breit-Pauli terms and no radiative terms, because P10 does not contain them.
Energies in hartree, infinite nuclear mass; the caller scales by mu/m and adds the nuclear motion.

Three methods, in decreasing rigour, each with its own stated error:

  1s^2, 1s2s singlet and triplet  the stationary flow is found variationally in the coordinates
                                  s = r1 + r2, t = r1 - r2, u = r12 (Hylleraas 1929), polynomials
                                  times exp(-k s / 2), every integral in closed form; 1s2s singlet
                                  is the second root (an upper bound, Hylleraas and Undheim 1930);
                                  error = the change from the next smaller basis
  higher s levels                 the quantum defect of the level computed for n = 2, held constant in n
  l >= 1                          outer flow hydrogenic around charge Z - 1, plus to first order
                                  the penetration into the inner flow and the exchange term, plus
                                  for l >= 2 the polarization of the inner flow; error = the first-order
                                  shift divided by Z and half the polarization term
"""
import functools
import itertools
import math

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize_scalar
from scipy.special import eval_genlaguerre


# ---------------------------------------------------------------- variational flows in s, t, u

def moment(a, b, c):
    """Integral of s^a t^b u^c exp(-s) over 0 < t < u < s."""
    return math.factorial(a + b + c + 2) / ((b + 1) * (b + c + 2))


def polynomial_integral(terms):
    return sum(coefficient * moment(a, b, c) for coefficient, a, b, c in terms)


def times(first, second):
    return [(x * y, a + d, b + e, c + f) for x, a, b, c in first for y, d, e, f in second
            if x * y != 0 and min(a + d, b + e, c + f) >= 0]


def derivatives(a, b, c):
    """Polynomial parts of the function s^a t^b u^c exp(-s/2) and of its derivatives in s, t, u."""
    return ([(1.0, a, b, c)],
            [(a, a - 1, b, c), (-0.5, a, b, c)],
            [(b, a, b - 1, c)],
            [(c, a, b, c - 1)])


@functools.lru_cache(maxsize=None)
def matrices(order, odd):
    """Kinetic, nuclear-attraction (per unit Z), repulsion, overlap and p1.p2 matrices at scale k = 1."""
    basis = [(a, 2 * m + odd, c) for a, m, c in itertools.product(range(order + 1), repeat=3) if a + 2 * m + c <= order]
    size = len(basis)
    kinetic, attraction, repulsion, overlap, momenta = (np.zeros((size, size)) for _ in range(5))
    volume = [(1.0, 2, 0, 1), (-1.0, 0, 2, 1)]                      # u (s^2 - t^2)
    for i, j in itertools.combinations_with_replacement(range(size), 2):
        f, fs, ft, fu = derivatives(*basis[i])
        g, gs, gt, gu = derivatives(*basis[j])
        overlap[i, j] = polynomial_integral(times(volume, times(f, g)))
        attraction[i, j] = polynomial_integral(times([(4.0, 1, 0, 1)], times(f, g)))
        repulsion[i, j] = polynomial_integral(times([(1.0, 2, 0, 0), (-1.0, 0, 2, 0)], times(f, g)))
        cross = (times([(1.0, 1, 0, 2), (-1.0, 1, 2, 0)], times(fu, gs) + times(fs, gu))      # s (u^2 - t^2)
                 + times([(1.0, 2, 1, 0), (-1.0, 0, 1, 2)], times(fu, gt) + times(ft, gu)))    # t (s^2 - u^2)
        kinetic[i, j] = polynomial_integral(times(volume, times(fs, gs) + times(ft, gt) + times(fu, gu)) + cross)
        # grad_1 psi . grad_2 psi in the same measure (the correlated motion of the nucleus needs <p1.p2>)
        momenta[i, j] = polynomial_integral(
            times([(1.0, 2, 0, 1), (1.0, 0, 2, 1), (-2.0, 0, 0, 3)], times(fs, gs) + [(-x, a, b, c) for x, a, b, c in times(ft, gt)])
            + [(-x, a, b, c) for x, a, b, c in times(volume, times(fu, gu)) + cross])
    lower = np.tril_indices(size, -1)
    for matrix in (kinetic, attraction, repulsion, overlap, momenta):
        matrix[lower] = matrix.T[lower]
    return kinetic, attraction, repulsion, overlap, momenta


def stationary(z, order, odd, root, with_momenta=False):
    """Energy of the root-th symmetric (odd = 0) or antisymmetric (odd = 1) flow, scale k optimized for it;
    with_momenta: also <p1.p2> in that flow."""
    kinetic, attraction, repulsion, overlap, momenta = matrices(order, odd)

    def energy(k):
        return eigh(k * k * kinetic - k * (z * attraction - repulsion), overlap, eigvals_only=True)[root]

    best = minimize_scalar(energy, bounds=(z / 4, 4 * z), method="bounded", options={"xatol": 1e-10})
    if not with_momenta:
        return best.fun
    k = best.x
    vector = eigh(k * k * kinetic - k * (z * attraction - repulsion), overlap)[1][:, root]      # normalized on the overlap
    return best.fun, k * k * vector @ momenta @ vector


ORDER = 8          # polynomials up to this total degree in s, t, u


@functools.lru_cache(maxsize=None)
def variational(z, odd, root=0):
    """(energy, change from the next smaller basis, <p1.p2>)."""
    best, momenta = stationary(z, ORDER, odd, root, with_momenta=True)
    return best, abs(stationary(z, ORDER - 1, odd, root) - best), momenta


# ---------------------------------------------------------------- outer flow around a screened centre

GRID = np.linspace(0, 1, 40001)[1:]


def radial(n, l, charge, r):
    """Normalized r R_nl(r) for a Coulomb centre."""
    rho = 2 * charge * r / n
    norm = math.sqrt((2 * charge / n) ** 3 * math.factorial(n - l - 1) / (2 * n * math.factorial(n + l)))
    return norm * r * rho ** l * np.exp(-rho / 2) * eval_genlaguerre(n - l - 1, 2 * l + 1, rho)


def first_order(z, n, l):
    """(penetration, exchange, <r^-4>) for the outer flow n l around charge Z - 1; inner flow 1s of charge Z."""
    edge = 40.0 * n * n / (z - 1)
    r = edge * GRID ** 3                                  # dense near the centre
    dr = np.gradient(r)
    outer = radial(n, l, z - 1, r)
    inner = radial(1, 0, z, r)
    penetration = -np.sum(outer ** 2 * (1 / r + z) * np.exp(-2 * z * r) * dr)
    density = inner * outer * dr
    inside = np.cumsum(density * r ** l) / r ** (l + 1)
    outside = np.cumsum((density / r ** (l + 1))[::-1])[::-1] * r ** l
    exchange = np.sum(inner * outer * dr * (inside + outside - density / r)) / (2 * l + 1)
    return penetration, exchange, np.sum(outer ** 2 / r ** 4 * dr) if l >= 1 else math.inf


@functools.lru_cache(maxsize=None)
def outer_binding(z, n, l, multiplicity):
    """(binding energy of the outer flow, error), hartree."""
    hydrogenic = (z - 1) ** 2 / (2 * n * n)
    penetration, exchange, inverse_fourth = first_order(z, n, l)
    shift = penetration + (exchange if multiplicity == 1 else -exchange)
    polarization = 9 / (4 * z ** 4) * inverse_fourth if l >= 2 else 0.0     # dipole polarizability 9 / (2 Z^4)
    return hydrogenic - shift + polarization, math.hypot((abs(penetration) + abs(exchange)) / z, polarization / 2)


def removal_energy(z, n, l, multiplicity):
    """(energy to remove the electron n l from the level 1s.nl of the given multiplicity, error, <p1.p2>), hartree,
    infinite nuclear mass; <p1.p2> (atomic units) is None where the method does not give it."""
    z = round(z)
    if multiplicity not in (1, 3) or n <= l or (n == 1 and multiplicity == 3) or z < 2:
        raise ValueError(f"no 1s.nl level with n = {n}, l = {l}, multiplicity {multiplicity}")
    ion = -z * z / 2
    if n == 1:
        energy, error, momenta = variational(z, 0)
        return ion - energy, error, momenta
    if l >= 1:
        return outer_binding(z, n, l, multiplicity) + (None,)
    energy, anchor_error, momenta = variational(z, 1) if multiplicity == 3 else variational(z, 0, 1)
    anchor = ion - energy
    if n == 2:
        return anchor, anchor_error, momenta
    defect = 2 - (z - 1) / math.sqrt(2 * anchor)
    value = (z - 1) ** 2 / (2 * (n - defect) ** 2)
    hydrogenic = (z - 1) ** 2 / (2 * n * n)
    return value, math.hypot(abs(value - hydrogenic) / z, anchor_error * (2 / n) ** 3), None
