"""P10: two electrons as one flow in the six-dimensional space of their positions.

The second-gradient law of P8 is applied to the density of the pair in configuration space,
with the Coulomb repulsion between the two; the flow is symmetric under exchange of the
positions for a singlet and antisymmetric for a triplet (the exchange rule is postulated with
P10, not derived).  Energies in hartree, infinite nuclear mass; the caller scales by mu/m.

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
    """Kinetic, nuclear-attraction (per unit Z), repulsion and overlap matrices at scale k = 1."""
    basis = [(a, 2 * m + odd, c) for a, m, c in itertools.product(range(order + 1), repeat=3) if a + 2 * m + c <= order]
    size = len(basis)
    kinetic, attraction, repulsion, overlap = (np.zeros((size, size)) for _ in range(4))
    volume = [(1.0, 2, 0, 1), (-1.0, 0, 2, 1)]                      # u (s^2 - t^2)
    for i, j in itertools.combinations_with_replacement(range(size), 2):
        f, fs, ft, fu = derivatives(*basis[i])
        g, gs, gt, gu = derivatives(*basis[j])
        overlap[i, j] = polynomial_integral(times(volume, times(f, g)))
        attraction[i, j] = polynomial_integral(times([(4.0, 1, 0, 1)], times(f, g)))
        repulsion[i, j] = polynomial_integral(times([(1.0, 2, 0, 0), (-1.0, 0, 2, 0)], times(f, g)))
        kinetic[i, j] = polynomial_integral(
            times(volume, times(fs, gs) + times(ft, gt) + times(fu, gu))
            + times([(1.0, 1, 0, 2), (-1.0, 1, 2, 0)], times(fu, gs) + times(fs, gu))      # s (u^2 - t^2)
            + times([(1.0, 2, 1, 0), (-1.0, 0, 1, 2)], times(fu, gt) + times(ft, gu)))     # t (s^2 - u^2)
    lower = np.tril_indices(size, -1)
    for matrix in (kinetic, attraction, repulsion, overlap):
        matrix[lower] = matrix.T[lower]
    return kinetic, attraction, repulsion, overlap


def stationary(z, order, odd, root):
    """Energy of the root-th symmetric (odd = 0) or antisymmetric (odd = 1) flow, scale k optimized for it."""
    kinetic, attraction, repulsion, overlap = matrices(order, odd)

    def energy(k):
        return eigh(k * k * kinetic - k * (z * attraction - repulsion), overlap, eigvals_only=True)[root]

    return minimize_scalar(energy, bounds=(z / 4, 4 * z), method="bounded", options={"xatol": 1e-10}).fun


ORDER = 8          # polynomials up to this total degree in s, t, u


@functools.lru_cache(maxsize=None)
def variational(z, odd, root=0):
    """(energy, change from the next smaller basis)."""
    best = stationary(z, ORDER, odd, root)
    return best, abs(stationary(z, ORDER - 1, odd, root) - best)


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
    """(energy to remove the electron n l from the level 1s.nl of the given multiplicity, error), hartree."""
    z = round(z)
    if multiplicity not in (1, 3) or n <= l or (n == 1 and multiplicity == 3) or z < 2:
        raise ValueError(f"no 1s.nl level with n = {n}, l = {l}, multiplicity {multiplicity}")
    ion = -z * z / 2
    if n == 1:
        energy, error = variational(z, 0)
        return ion - energy, error
    if l >= 1:
        return outer_binding(z, n, l, multiplicity)
    energy, anchor_error = variational(z, 1) if multiplicity == 3 else variational(z, 0, 1)
    anchor = ion - energy
    if n == 2:
        return anchor, anchor_error
    defect = 2 - (z - 1) / math.sqrt(2 * anchor)
    value = (z - 1) ** 2 / (2 * (n - defect) ** 2)
    hydrogenic = (z - 1) ** 2 / (2 * n * n)
    return value, math.hypot(abs(value - hydrogenic) / z, anchor_error * (2 / n) ** 3)
