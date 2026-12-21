"""Read a JSON array of [V, same00, diff00, same01, diff01, same10, diff10] on stdin.

No file access or fourth-curve input. Return both predictions, with propagated
covariance in row order, or an explicit abstention. Requires NumPy 2 and SciPy.
"""
import json
import sys

import numpy as np
from scipy.optimize import least_squares


class Abstain(ValueError):
    """No identifiable, physical prediction under the frozen fit."""


def counts_to_e(counts):
    n = counts.sum(axis=-1)
    if (not np.isfinite(counts).all() or (counts < 0).any()
            or (counts != np.floor(counts)).any() or (n <= 0).any()):
        raise Abstain("invalid or empty coincidence counts")
    e = (counts[..., 0] - counts[..., 1]) / n
    return e, np.sqrt(np.maximum(1 - e*e, 1/n) / n)


def initialize(t, y, sigma):
    """Free complex coefficients at each trial frequency, weighted by shot noise."""
    cycles = np.linspace(0.25, 2.75, 101)
    arg = (2*np.pi*cycles[:, None]) * t
    basis = np.stack((np.cos(arg), -np.sin(arg)), axis=-1)
    x = basis[:, None, :, :] / sigma.T[None, :, :, None]
    z = (y / sigma).T[:, :, None]
    xt = x.swapaxes(-1, -2)
    coef = np.linalg.solve(xt @ x, xt @ z)
    chi = ((x @ coef - z)**2).sum(axis=(1, 2, 3))
    k = chi.argmin()
    if np.min(chi[np.abs(cycles - cycles[k]) > 0.25]) - chi[k] < 25:
        raise Abstain("unresolved frequency")
    c = coef[k, :, 0, 0] + 1j*coef[k, :, 1, 0]
    return np.r_[2*np.pi*cycles[k], np.angle(c), np.abs(c)]


def jacobian(fn, p):
    step = np.eye(len(p))*1e-6
    return np.column_stack([(fn(p+h) - fn(p-h))/2e-6 for h in step])


def fit(rows, common=False):
    if rows.ndim != 2 or rows.shape[1] != 7:
        raise Abstain("only V and three pairs of counts are allowed")
    v = rows[:, 0]
    span = np.ptp(v)
    if (not np.isfinite(v).all() or np.unique(v).size < 12
            or np.max(np.diff(np.unique(v))) > span/6):
        raise Abstain("insufficient voltage coverage")
    if len({tuple(row) for row in rows}) != len(rows):
        raise Abstain("duplicate calibration packet")
    t = (v - v.mean()) / span
    y, sigma = counts_to_e(rows[:, 1:].reshape(-1, 3, 2))
    initial = initialize(t, y, sigma)
    if common:
        initial = np.r_[initial[:4], initial[4:].mean()]

    def train(p):
        return p[4:] * np.cos(p[0]*t[:, None] + p[1:4])

    # No C11 constraint, even as a prior, enters the three-curve fit.
    sol = least_squares(lambda p: ((train(p) - y)/sigma).ravel(), initial,
                        jac="3-point", max_nfev=100, ftol=1e-11, xtol=1e-11)
    p = sol.x
    if (not sol.success or not np.isfinite(p).all()
            or not 0.25 < p[0]/(2*np.pi) < 2.75
            or np.linalg.cond(sol.jac) > 1e6):
        raise Abstain("unstable fit or frequency outside search")
    if np.any((p[4:] <= 0) | (p[4:] > 1)):
        raise Abstain("nonphysical calibration contrast")
    cov = np.linalg.inv(sol.jac.T @ sol.jac)
    if np.any(p[4:] <= 5*np.sqrt(np.diag(cov)[4:])):
        raise Abstain("unresolved calibration contrast")

    def c11(q):
        c00, c01, c10 = q[4:] * np.exp(1j*q[1:4])
        return c01*c10/c00

    if abs(c11(p)) > 1:
        raise Abstain("nonphysical predicted contrast")

    def predict(q):
        return (c11(q) * np.exp(1j*q[0]*t)).real

    j = jacobian(predict, p)
    return dict(slope_rad_per_v=float(p[0]/span),
                phase11_rad_at_0V=float(np.angle(c11(p)*np.exp(-1j*p[0]*v.mean()/span))),
                contrast11=float(abs(c11(p))), training_chi2=float(2*sol.cost),
                calibration=train(p).tolist(), predicted11=predict(p).tolist(),
                covariance11=(j @ cov @ j.T).tolist())


def forecasts(rows):
    results = {}
    for model in ("factorized", "common"):
        try:
            results[model] = fit(np.asarray(rows, dtype=float), common=model == "common")
        except (ValueError, TypeError, np.linalg.LinAlgError) as exc:
            results[model] = {"abstain": str(exc)}
    results["independent"] = {"abstain": "no calibration for fourth contrast"}
    return results


if __name__ == "__main__":
    print(json.dumps(forecasts(json.load(sys.stdin)), allow_nan=False))
