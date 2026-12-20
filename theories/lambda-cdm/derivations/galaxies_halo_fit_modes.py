#!/usr/bin/env python3
"""How should the status-quo theory fit a halo to calibration data?  Four ways compared on the DEV split of
galaxies/sparc-outer-from-inner (80 galaxies), once, on 2026-12-15; the last one was adopted.

    python3 theories/lambda-cdm/derivations/galaxies_halo_fit_modes.py       (from the repository root)

  none    no fit: the abundance-matching halo                     pooled chi2/n 47.6   median galaxy 6.95
  flat    NFW (M200, c) free within wide bounds + M/L prior       26.9                 2.79
  cprior  as flat, with a prior on c (0.11 dex)                   19.1                 2.85
  lcdm    priors on log M200 (0.3 dex) and log c (0.11 dex)       16.4                 2.24
  (for reference: 'the curve stays at its last inner value'        7.3                 1.49)

The adopted version uses round prior widths of 0.3 and 0.1 dex, declared as postulated parameters
(halo_mass_prior_dex, halo_conc_prior_dex).  The 0.11 tried here was a recollection of the scatter of
concentrations in simulations and is not used.  The holdout split was not looked at for this choice.
Numbers above were obtained with H0 = 68 km/s/Mpc and the relations of Genzel et al. 2020 as declared
in observables.d/galaxies.yaml; re-running reproduces them up to later changes of the shared parameters.
"""
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "lambda-cdm" / "modules"))

from harness import constants, evalspec, scoring, theory  # noqa: E402
import galaxies as sq  # noqa: E402


class Ctx:
    calibration = None


def main():
    manifest = theory.load_manifest("lambda-cdm")
    Ctx.constants = constants.select(manifest["constants"])
    Ctx.parameters = {p["name"]: p["value"] for p in manifest["parameters"] if "value" in p}
    evaluation = evalspec.load("galaxies/sparc-outer-from-inner")
    prior = evaluation.spec["outputs"]["v_circ_kms"]["prior"]
    dev = [case for case in evaluation.cases if case["split"] == "dev"]

    def fit(case, mode):
        cal = case["calibration"]
        target = np.asarray(cal["targets"]["v_circ_kms"])
        error = np.asarray(cal["sigma"]["v_circ_kms"])
        mass0 = sq.halo_log_mass(Ctx, sq.stellar_mass(cal["inputs"]), 0.0)
        conc0 = sq.halo_log_concentration(Ctx, 0.0)

        def residuals(x):
            out = list((sq.total_speed(Ctx, cal["inputs"], *x) - target) / error) + [x[2] / 0.1]
            if mode in ("cprior", "lcdm"):
                out.append((x[1] - conc0) / 0.11)
            if mode == "lcdm":
                out.append((x[0] - mass0) / 0.3)
            return np.array(out)

        starts = [(mass0, conc0)] if mode == "lcdm" else [(mass0, conc0), (mass0 - 1, conc0 + 0.4), (mass0 + 1, conc0 - 0.4), (mass0, conc0 + 0.6)]
        best = None
        for a, b in starts:
            result = least_squares(residuals, [a, b, 0.0], bounds=([7, 0, -0.5], [15, 2, 0.5]))
            if best is None or result.cost < best.cost:
                best = result
        return sq.total_speed(Ctx, case["inputs"], *best.x)

    for mode in ("none", "flat", "cprior", "lcdm", "last value"):
        total = points = 0
        per_galaxy = []
        for case in dev:
            target = np.asarray(case["targets"]["v_circ_kms"])
            if mode == "none":
                inputs = case["inputs"]
                prediction = sq.total_speed(Ctx, inputs, sq.halo_log_mass(Ctx, sq.stellar_mass(inputs), 0.0), sq.halo_log_concentration(Ctx, 0.0))
            elif mode == "last value":
                prediction = np.full(target.size, case["calibration"]["targets"]["v_circ_kms"][-1])
            else:
                prediction = fit(case, mode)
            block = scoring.score_block(target, scoring.case_covariance(case, "v_circ_kms", target), prediction, prior)
            total, points = total + block["chi2"], points + block["n"]
            per_galaxy.append(block["chi2"] / block["n"])
        print(f"{mode:10s} dev: pooled chi2/n {total / points:6.2f}   median galaxy {np.median(per_galaxy):5.2f}")


if __name__ == "__main__":
    main()
