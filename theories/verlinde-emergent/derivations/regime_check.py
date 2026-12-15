#!/usr/bin/env python3
"""What the rotation-curve failure of emergent gravity consists of (dev split only, nothing is fitted).

    python3 theories/verlinde-emergent/derivations/regime_check.py > theories/verlinde-emergent/derivations/regime_check.out

Three questions about galaxies/sparc-rotation-curves, answered with the eval's own chi-squared:

  1. How does Eq. 14 (with the slope of the mass profile, as implemented) compare with the
     point-mass form of Eq. 17 applied at every radius, g = g_bar + sqrt(a0 g_bar)?
  2. How much of the misfit comes from points outside the theory's stated regime (g_bar > a0)?
     Answered with diagonal errors only (the per-galaxy modes couple points across the regime
     boundary, so a split of the full chi2 does not exist), as the mean of squared residuals
     over the published per-point errors, in log space.
  3. Which H0 would the rotation curves choose, if it were free?  (For the record: the declared
     value is not this one.  The theory's H0 is a cosmological measurement, not a galaxy fit.)

Run from the repository root.
"""
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "verlinde-emergent" / "modules"))

from harness import constants, evalspec, scoring  # noqa: E402
from harness import theory as theory_module  # noqa: E402
import galaxies  # noqa: E402
import medium  # noqa: E402

MANIFEST = theory_module.load_manifest("verlinde-emergent")


class Ctx:
    constants = constants.select(MANIFEST["constants"])
    parameters = {entry["name"]: entry["value"] for entry in MANIFEST["parameters"]}
    calibration = None


def eq14(inputs):
    return galaxies.speeds([inputs], Ctx)[0][0]


def eq17(inputs):
    radius = galaxies.radii_m(inputs, Ctx)
    squared = galaxies.baryonic_speed_squared(inputs)
    total = squared + medium.point_mass_response(squared / radius, Ctx) * radius
    return np.sqrt(np.maximum(total, 1e6)) / 1e3


def pooled(cases, prior, model):
    total, n, per_case = 0.0, 0, []
    for case in cases:
        target = np.asarray(case["targets"]["v_circ_kms"], dtype=float)
        block = scoring.score_block(target, scoring.case_covariance(case, "v_circ_kms", target), model(case["inputs"]), prior)
        total, n = total + block["chi2"], n + block["n"]
        per_case.append(block["chi2"] / block["n"])
    return total / n, float(np.median(per_case)), n


def by_regime(cases, model):
    inside, outside = [], []
    for case in cases:
        inputs = case["inputs"]
        target = np.asarray(case["targets"]["v_circ_kms"], dtype=float)
        sigma = np.sqrt(np.diag(scoring.case_covariance(case, "v_circ_kms", target)))
        pull = np.log10(model(inputs) / target) / (sigma / (target * np.log(10.0)))      # log space, as the eval scores
        doubtful = medium.outside_regime(galaxies.baryonic_speed_squared(inputs) / galaxies.radii_m(inputs, Ctx), Ctx)
        inside.extend(pull[~doubtful] ** 2)
        outside.extend(pull[doubtful] ** 2)
    return np.array(inside), np.array(outside)


def main():
    evaluation = evalspec.load("galaxies/sparc-rotation-curves")
    prior = evaluation.spec["outputs"]["v_circ_kms"]["prior"]
    dev = [case for case in evaluation.cases if case["split"] == "dev"]
    print(f"dev cases: {len(dev)};  a0 = c H0 / 6 = {medium.acceleration_scale(Ctx):.3e} m/s^2 for H0 = {Ctx.parameters['H0_km_s_mpc']}")
    print("\n1. pooled chi2/n and median galaxy chi2/n on the dev split")
    for label, model in (("Eq. 14, slope of the mass profile (as implemented)", eq14), ("Eq. 17, point-mass form at every radius", eq17)):
        chi2, median, n = pooled(dev, prior, model)
        print(f"   {label:52s} pooled {chi2:6.2f}   median {median:5.2f}   ({n} points)")
    print("\n2. mean squared pull with the diagonal of the eval's covariance, by regime")
    for label, model in (("Eq. 14", eq14), ("Eq. 17", eq17)):
        inside, outside = by_regime(dev, model)
        print(f"   {label}:  g_bar < a0: {inside.mean():6.2f} ({inside.size} points)    g_bar > a0: {outside.mean():6.2f} ({outside.size} points)")
    bias = np.concatenate([np.log10(eq14(case["inputs"]) / np.asarray(case["targets"]["v_circ_kms"], dtype=float)) for case in dev])
    print(f"   Eq. 14: mean log10(predicted / observed speed) = {bias.mean():+.3f} dex; predicted above observed at {100 * (bias > 0).mean():.0f}% of the points")
    print("\n3. H0 the dev rotation curves would choose (not used)")
    declared = Ctx.parameters["H0_km_s_mpc"]
    for label, model in (("Eq. 14", eq14), ("Eq. 17", eq17)):
        def cost(h0):
            Ctx.parameters["H0_km_s_mpc"] = h0
            return pooled(dev, prior, model)[0]
        best = minimize_scalar(cost, bounds=(10.0, 150.0), method="bounded", options={"xatol": 1e-3})
        print(f"   {label}: H0 = {best.x:6.1f} km/s/Mpc  (a0 = {medium.acceleration_scale(Ctx):.2e})   pooled chi2/n {best.fun:.2f}")
        Ctx.parameters["H0_km_s_mpc"] = declared


if __name__ == "__main__":
    main()
