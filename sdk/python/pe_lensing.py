"""Theory-neutral thin-lens projection for theories written in Python.

A theory that gives the apparent (dynamical) mass of a spherical lens as a
function of radius gets the weak-lensing observable of the suite from here.
No physical constant and no measured number lives in this file.

    from pe_lensing import lensing_ratio
    ratio = lensing_ratio(x, enclosed)      # 4 G DeltaSigma(R) / g_N(R) at R = x

(Written for the galaxies pack as part of theories/mond; moved here so that
theories share the arithmetic without borrowing one another's physics.)
"""
import math

import numpy as np

THETA, WEIGHT = np.polynomial.legendre.leggauss(64)
THETA = 0.25 * math.pi * (THETA + 1.0)          # nodes on (0, pi/2)
WEIGHT = 0.25 * math.pi * WEIGHT


def lensing_ratio(x, enclosed):
    """4 G DeltaSigma(R) / g_N(R) for a spherical lens, R = x in the units of 'enclosed'.

    enclosed(r) is the apparent (dynamical) mass within r in units of the true
    point mass.  Thin-lens projection with r = R / sin(theta):
        M_2D(R) = M(R) + Int M'(r) (1 - cos) R cos / sin^2 dtheta
        pi R^2 Sigma(R) = (R / 2) Int M'(r) dtheta
    and 4 G DeltaSigma = (4 / pi) (G / R^2) (M_2D - pi R^2 Sigma).
    A point mass gives 4/pi; an isothermal sphere gives the true acceleration.
    """
    x = np.atleast_1d(np.asarray(x, dtype=float))[:, None]
    r = x / np.sin(THETA)[None, :]
    step = 1e-4
    slope = (enclosed(r * (1.0 + step)) - enclosed(r * (1.0 - step))) / (2.0 * step * r)
    cosine, sine = np.cos(THETA)[None, :], np.sin(THETA)[None, :]
    projected = enclosed(x[:, 0]) + np.sum(WEIGHT * slope * (1.0 - cosine) * x * cosine / sine ** 2, axis=1)
    column = 0.5 * x[:, 0] * np.sum(WEIGHT * slope, axis=1)
    return (4.0 / math.pi) * (projected - column)
