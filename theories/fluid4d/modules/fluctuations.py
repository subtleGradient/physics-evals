"""P9, the lower end of the spectrum of field fluctuations that shakes a bound electron: the Bethe logarithm.

A free electron follows every mode of the electromagnetic field below the upper cutoff (chosen
as m c^2 / hbar, see atomic.py), and its mean square displacement is logarithmic in the
frequency.  A bound electron does not follow modes slower than its own motion.  Summing its
linear response over its excitations m (energies E_m, matrix elements of the force between the
level and the l = 1 states) replaces the lower limit by a mean excitation energy K (Bethe 1947).
This is the quantity theories/status-quo/modules/atomic_bethe.py also computes; the method here
(a grid) was written independently and is checked in derivations/04_fluctuation_cutoff.py:

    ln K = sum_m |<m| grad V |n>|^2 ln|E_m - E_n| / (E_m - E_n)  /  sum_m |<m| grad V |n>|^2 / (E_m - E_n).

The sum is done here on a radial grid: the l = 1 states in a box are the eigenvectors of a
tridiagonal matrix (coordinate r = x^2, so that the fast modes near the centre, which
dominate, are resolved).  Nothing is tabulated.  K scales as Z^2 times the reduced mass.
"""
import functools
import math

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import eval_genlaguerre

POINTS = 3000           # grid points in x = sqrt(r); the error falls as 1/POINTS^2 and is extrapolated away
BOX_EDGE = 30           # x at the wall, in sqrt(Bohr radius): r = BOX_EDGE^2


@functools.lru_cache(maxsize=None)
def p_flows(points):
    """Energies (hartree, Z = 1) and grid vectors of the l = 1 flows in the box."""
    step = BOX_EDGE / (points + 1)
    x = step * np.arange(1, points + 1)
    weight = 4 * x * x                                     # dr = 2x dx, twice: P = sqrt(2x) u
    diagonal = (1 / step ** 2 + (4 + 3 / 8) / x ** 2 - 4) / weight
    off = -1 / (2 * step ** 2) / np.sqrt(weight[:-1] * weight[1:])
    energies, vectors = eigh_tridiagonal(diagonal, off)
    return x, energies, vectors


def s_flow(n, r):
    """r R_n0(r) of the Coulomb problem, Z = 1, unnormalized (the norm cancels)."""
    rho = 2 * r / n
    return r * np.exp(-rho / 2) * eval_genlaguerre(n - 1, 1, rho)


def on_grid(n, points):
    x, energies, vectors = p_flows(points)
    force = np.sqrt(2 * x) * s_flow(n, x * x) / x ** 4     # grad V acting on the level, in the grid's measure
    amplitude = vectors.T @ force
    gap = energies + 1 / (2 * n * n)                       # hartree
    keep = np.abs(gap) > np.finfo(float).eps ** 0.5
    weight = amplitude[keep] ** 2 / gap[keep]
    return float(np.sum(weight * np.log(2 * np.abs(gap[keep]))) / np.sum(weight))


@functools.lru_cache(maxsize=None)
def log_mean_excitation(n):
    """ln(K / Z^2 Rydberg) for the level n s, extrapolated to zero grid step from two grids."""
    fine, coarse = on_grid(n, POINTS), on_grid(n, POINTS // 2)
    return fine + (fine - coarse) / 3


def log_frequency_ratio(z_alpha, n, ratio):
    """ln(omega_max / omega_min) = ln(m c^2 / K) for the level n s; ratio = mu / m."""
    rydberg = z_alpha ** 2 * ratio / 2                     # Z^2 Rydberg in units of m c^2
    return -math.log(rydberg) - log_mean_excitation(n)
