#!/usr/bin/env python3
"""Theory-independent checks of the SPARC error model (galaxies/sparc-rotation-curves).

    python3 evals/galaxies/diagnostics/error_model_checks.py > evals/galaxies/diagnostics/error_model_checks.out

1. Neighbour interpolation.  Each interior point of a rotation curve is predicted
   by linear interpolation of its two neighbours (at lag 1, 2, 3, 4).  If the
   published errors were independent noise on a smooth curve the normalised
   squared residual would have mean 1 and median 0.45.  Uses V_obs and errV only.
2. Where the chi-squared of a smooth law sits: per-galaxy distribution for the
   one-function law g = g_N / (1 - exp(-sqrt(g_N/a0))), a0 fitted on the dev split.
3. A flexible reference: NFW halo + stellar mass-to-light scale fitted to the
   WHOLE curve of each galaxy (3 numbers per galaxy), scored like a theory.
4. Sensitivity of the pooled chi-squared to the unknown correlation between the
   per-point errors (three alternative structures).

None of this uses a theory under test; items 2-4 use reference curves only to
locate the ceiling of the statistic.
"""
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares, minimize_scalar

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from harness import constants, evalspec  # noqa: E402

EVAL = evalspec.load("galaxies/sparc-rotation-curves")
CTX = evalspec.BuildContext(EVAL.directory)
SHARED = CTX.pack_module()
VALUES = SHARED.adopted(CTX)
GALAXIES = SHARED.galaxies(CTX)
SPLIT = {case["id"]: case["split"] for case in EVAL.cases}
KPC = SHARED.KPC_M
H0_REFERENCE = 70.0e3 / (1e6 * constants.CONSTANTS["pc"][0])     # 1/s; only sets the meaning of M200 in the reference fit


def points_covariance(table, kind):
    error = table[:, 2]
    index = np.arange(table.shape[0])
    if kind == "independent (adopted)":
        return np.diag(error ** 2)
    if kind == "AR(1), rho = 0.7":
        return np.outer(error, error) * 0.7 ** np.abs(index[:, None] - index[None, :])
    if kind == "26% independent + 74% common":
        return 0.26 * np.diag(error ** 2) + 0.74 * np.outer(error, error)
    if kind == "independent, variances x (1+rho)/(1-rho)":
        return np.diag(error ** 2) * (1.7 / 0.3)
    raise ValueError(kind)


def full_covariance(row, table, kind="independent (adopted)"):
    cov = points_covariance(table, kind)
    for fraction in SHARED.error_modes(row, table, VALUES).values():
        u = fraction * table[:, 1]
        cov = cov + np.outer(u, u)
    return cov


def chi2_log(prediction, table, cov):
    residual = np.log10(prediction) - np.log10(table[:, 1])
    jacobian = 1.0 / (table[:, 1] * math.log(10.0))
    return float(residual @ np.linalg.solve(cov * np.outer(jacobian, jacobian), residual))


def law(table, a0):
    squared = np.maximum(SHARED.baryonic_speed_squared(table, VALUES), 1.0) * 1e6
    radius = table[:, 0] * KPC
    g_newton = squared / radius
    return np.sqrt(squared / (-np.expm1(-np.sqrt(g_newton / a0)))) / 1e3


def newton(table):
    return np.sqrt(np.maximum(SHARED.baryonic_speed_squared(table, VALUES), 1.0))


def neighbour_test():
    print("1. NEIGHBOUR INTERPOLATION (independent errors would give mean 1, median 0.45)")
    for lag in (1, 2, 3, 4):
        z2 = []
        for _, _, table in GALAXIES:
            radius, speed, error = table[:, 0], table[:, 1], table[:, 2]
            for i in range(lag, table.shape[0] - lag):
                a, b = i - lag, i + lag
                w_b = (radius[i] - radius[a]) / (radius[b] - radius[a])
                w_a = 1.0 - w_b
                variance = error[i] ** 2 + (w_a * error[a]) ** 2 + (w_b * error[b]) ** 2
                z2.append((speed[i] - w_a * speed[a] - w_b * speed[b]) ** 2 / variance)
        z2 = np.array(z2)
        print(f"   lag {lag}: {z2.size} points, mean z^2 = {z2.mean():.3f}, median z^2 = {np.median(z2):.3f}")
    print("   -> at lag 1 the curves are about four times smoother (in variance) than independent errors allow;")
    print("      the growth with lag is real curvature of the curves, not noise.")


def law_fit():
    dev = [(row, table) for name, row, table in GALAXIES if SPLIT[name] == "dev"]
    best = minimize_scalar(lambda x: sum(chi2_log(law(t, 10.0 ** x), t, full_covariance(r, t)) for r, t in dev),
                           bounds=(-10.5, -9.5), method="bounded", options={"xatol": 1e-5})
    return 10.0 ** best.x


def distribution(a0):
    print(f"2. WHERE THE CHI-SQUARED IS (one-function law, a0 = {a0:.3e} m/s^2 fitted on the dev split)")
    rows = [(name, chi2_log(law(table, a0), table, full_covariance(row, table)), table.shape[0]) for name, row, table in GALAXIES]
    chi2 = np.array([r[1] for r in rows])
    n = np.array([r[2] for r in rows])
    per = chi2 / n
    print(f"   pooled chi2/n = {chi2.sum() / n.sum():.2f} ({n.sum()} points, {len(rows)} galaxies); median galaxy {np.median(per):.2f}")
    print(f"   galaxies with chi2/n < 1: {np.mean(per < 1):.0%}; < 2: {np.mean(per < 2):.0%}; > 5: {np.mean(per > 5):.0%}")
    order = np.argsort(-chi2)
    print(f"   share of the pooled chi2 in the 10 worst galaxies: {chi2[order[:10]].sum() / chi2.sum():.0%}; in the 20 worst: {chi2[order[:20]].sum() / chi2.sum():.0%}")
    for i in order[:10]:
        table = next(t for name, _, t in GALAXIES if name == rows[i][0])
        print(f"      {rows[i][0]:12s} chi2 {chi2[i]:7.1f}  points {n[i]:3d}  chi2/n {per[i]:5.1f}  median errV/V {np.median(table[:, 2] / table[:, 1]):.3f}")


def flexible_reference():
    print("3. FLEXIBLE REFERENCE (NFW halo + mass-to-light scale, 3 numbers per galaxy, fitted to the whole curve)")

    def mu(y):
        return np.log1p(y) - y / (1.0 + y)

    def halo(radius_kpc, log_v200, log_c):
        v200, c = 10.0 ** log_v200, 10.0 ** log_c
        x = radius_kpc * KPC / (v200 * 1e3 / (10.0 * H0_REFERENCE))
        return v200 ** 2 * mu(c * x) / (x * mu(c))

    chi2_diag = chi2_full = points = fitted = 0
    per_diag, per_full = [], []
    for name, row, table in GALAXIES:
        if table.shape[0] < 6:
            continue
        gas, disk, bulge = SHARED.components_squared(table, VALUES)

        def model(p):
            return np.sqrt(np.maximum(gas + 10.0 ** p[2] * (disk + bulge) + halo(table[:, 0], p[0], p[1]), 1.0))

        def residuals(p):
            return np.concatenate([(model(p) - table[:, 1]) / table[:, 2], [p[2] / VALUES["upsilon_scatter_dex"]]])

        best = None
        for v0 in (1.6, 2.0, 2.4):
            for c0 in (0.5, 1.0, 1.5):
                fit = least_squares(residuals, [v0, c0, 0.0], bounds=([0.5, 0.0, -0.5], [3.0, 2.0, 0.5]))
                if best is None or fit.cost < best.cost:
                    best = fit
        n = table.shape[0]
        c_full = chi2_log(model(best.x), table, full_covariance(row, table))
        chi2_diag += 2.0 * best.cost
        chi2_full += c_full
        points += n
        fitted += 3
        per_diag.append(2.0 * best.cost / (n - 3))
        per_full.append(c_full / n)
    print(f"   {len(per_diag)} galaxies with >= 6 points, {points} points, {fitted} fitted numbers")
    print(f"   its own objective (independent errors): chi2/dof = {chi2_diag / (points - fitted):.2f} pooled, {np.median(per_diag):.2f} median galaxy")
    print(f"   scored like a theory (adopted covariance, no credit for the fitted numbers): chi2/n = {chi2_full / points:.2f} pooled, {np.median(per_full):.2f} median galaxy")


def sensitivity(a0):
    print("4. SENSITIVITY TO THE CORRELATION OF THE PER-POINT ERRORS (pooled chi2/n | median galaxy)")
    for kind in ("independent (adopted)", "AR(1), rho = 0.7", "26% independent + 74% common", "independent, variances x (1+rho)/(1-rho)"):
        line = f"   {kind:42s}"
        for label, curve in (("law", lambda t: law(t, a0)), ("newton", newton)):
            chi2 = np.array([chi2_log(curve(t), t, full_covariance(r, t, kind)) for _, r, t in GALAXIES])
            n = np.array([t.shape[0] for _, _, t in GALAXIES])
            line += f"  {label}: {chi2.sum() / n.sum():6.2f} | {np.median(chi2 / n):5.2f}"
        print(line)
    print("   (the last row is shown only to record that it was considered and rejected: nothing fixes its factor.)")


if __name__ == "__main__":
    neighbour_test()
    a0 = law_fit()
    distribution(a0)
    flexible_reference()
    sensitivity(a0)
