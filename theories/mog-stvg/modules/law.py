"""The weak-field acceleration law of scalar-tensor-vector gravity.

Moffat, arXiv:gr-qc/0506021, Eq. (54):

    a(r) = -(G0 M / r^2) { 1 + sqrt(M0 / M) [ 1 - exp(-r/r0) (1 + r/r0) ] }

G0 is Newton's constant as measured at short distance, M the total mass of the source, M0 and r0 the two
fitted numbers.  The bracket grows from (r/r0)^2 / 2 at small r to 1 at large r, where the law is
Newton's with G_infinity = G0 (1 + sqrt(M0/M)).
"""
import numpy as np

SMALL = 1.0e-3


def bracket(x):
    """1 - exp(-x)(1 + x), without cancellation at small x (series to x^4)."""
    x = np.asarray(x, dtype=float)
    series = x ** 2 / 2.0 - x ** 3 / 3.0 + x ** 4 / 8.0
    with np.errstate(over="ignore"):
        closed = -np.expm1(-x) - x * np.exp(-x)
    return np.where(x < SMALL, series, closed)


def enhancement(radius_over_r0, mass_msun, ctx):
    """G(r) / G0 of Eq. (58)."""
    return 1.0 + np.sqrt(ctx.parameters["M0_msun"] / mass_msun) * bracket(radius_over_r0)
