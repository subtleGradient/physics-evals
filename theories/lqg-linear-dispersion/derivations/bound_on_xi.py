#!/usr/bin/env python3
"""What the data of lorentz/vacuum-dispersion-grb say about xi, on the eval's own error model.

    python3 theories/lqg-linear-dispersion/derivations/bound_on_xi.py > theories/lqg-linear-dispersion/derivations/bound_on_xi.out

xi is NOT fitted: the manifest declares xi = 1 (E_QG = E_Planck) and this script does not change
it.  It reports, for the record, the value of xi the eval's Gaussian error model prefers, the
one-sided 95% bound, and how far xi = 1 and xi = 0 are from the data, so that the verdict on the
board (a chi2 per degree of freedom over eight numbers, four of which do not depend on xi) can be
read next to the statement "Fermi-LAT excluded a linear term at the Planck scale".
Run from the repository root.
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "lqg-linear-dispersion" / "modules"))

from harness import constants, evalspec, scoring, theory as theory_module  # noqa: E402

import dispersion  # noqa: E402


class Ctx:
    outputs = {"lag_linear_s_per_gev": {}, "lag_quadratic_s_per_gev2": {}}
    calibration = None


def main():
    manifest = theory_module.load_manifest("lqg-linear-dispersion")
    Ctx.constants = constants.select(manifest["constants"])
    Ctx.parameters = {"xi_linear": 1.0}
    evaluation = evalspec.load("lorentz/vacuum-dispersion-grb")
    print(f"E_Planck = {dispersion.planck_energy_gev(Ctx):.4e} GeV")
    print("burst          lag per GeV at xi = 1 (s)   measured (s/GeV)      in units of the xi = 1 lag")
    weights, weighted, chi2_quadratic = 0.0, 0.0, 0.0
    rows = []
    for case in evaluation.cases:
        unit = dispersion.photon_time_of_flight(case["inputs"], Ctx)["lag_linear_s_per_gev"]
        target = np.atleast_1d(np.asarray(case["targets"]["lag_linear_s_per_gev"], dtype=float))
        sigma = float(np.sqrt(scoring.case_covariance(case, "lag_linear_s_per_gev", target)[0, 0]))
        value, error = float(target[0]) / unit, sigma / unit
        rows.append((value, error))
        weights += 1 / error ** 2
        weighted += value / error ** 2
        quadratic = np.atleast_1d(np.asarray(case["targets"]["lag_quadratic_s_per_gev2"], dtype=float))
        chi2_quadratic += float(quadratic[0]) ** 2 / float(scoring.case_covariance(case, "lag_quadratic_s_per_gev2", quadratic)[0, 0])
        print(f"{case['id']:14s} {unit:10.4f}                  {float(target[0]):+8.4f} +- {sigma:6.4f}    xi = {value:+6.2f} +- {error:5.2f}")
    best, error = weighted / weights, weights ** -0.5

    def chi2(xi):
        return sum(((value - xi) / sigma) ** 2 for value, sigma in rows)

    print(f"\ncombined (inverse-variance):  xi = {best:+.2f} +- {error:.2f}")
    print(f"one-sided 95% upper bound:    xi < {best + 1.645 * error:.2f},  i.e.  E_QG > {1 / (best + 1.645 * error):.1f} E_Planck")
    print(f"xi = 1 is {(1 - best) / error:.1f} standard deviations from the preferred value (Delta chi2 = {chi2(1) - chi2(best):.1f} for one parameter)")
    print(f"xi = 0 is {abs(best) / error:.1f} standard deviations from it")
    n = 2 * len(rows)
    print(f"\nthe board's statistic: chi2 over all {n} numbers (linear and quadratic coefficients of {len(rows)} bursts)")
    print(f"  quadratic coefficients, answered as zero by every row: chi2 = {chi2_quadratic:.2f}")
    print(f"  xi = 0 (Lorentz invariance): chi2 = {chi2(0) + chi2_quadratic:.2f},  chi2/dof = {(chi2(0) + chi2_quadratic) / n:.2f}")
    print(f"  xi = 1 (this row):           chi2 = {chi2(1) + chi2_quadratic:.2f},  chi2/dof = {(chi2(1) + chi2_quadratic) / n:.2f}   (PASS up to 2, TENSION up to 4)")


if __name__ == "__main__":
    main()
