#!/usr/bin/env python3
"""Fit a total cross-section parametrization on the dev split of particle/total-cross-section-pp.

    python3 theories/strong-phenomenology/derivations/fit_total_cross_section.py [theory]

theory: status-quo (default; the six sigma_tot_* parameters of the log^2 form)
        regge-simple-pole (the five parameters of the Donnachie-Landshoff form)

Minimizes the chi-squared the harness will compute (residuals in log10, because
the eval's prior is log-uniform) over the theory's declared parameters, starting
from the values in its manifest.  Only cases with split == "dev" (sqrt(s) below
1 TeV) are read.  Prints the optimum, the chi-squared after rounding to four
significant digits, and, for information only, nothing about the holdout.
"""
import sys

import numpy as np
from scipy.optimize import least_squares

from particle_common import ROOT, context, module

sys.path.insert(0, str(ROOT))
from harness import evalspec  # noqa: E402

EVAL = "particle/total-cross-section-pp"
NAMES = {
    "strong-phenomenology": ["sigma_tot_m_gev", "sigma_tot_p_mb", "sigma_tot_r1_mb", "sigma_tot_eta1", "sigma_tot_r2_mb", "sigma_tot_eta2"],
    "regge-simple-pole": ["pomeron_x_mb", "pomeron_epsilon", "reggeon_eta", "reggeon_y_pp_mb", "reggeon_y_pbarp_mb"],
}


def main(theory):
    names = NAMES[theory]
    dev = [case for case in evalspec.load(EVAL).cases if case["split"] == "dev"]
    physics = module(theory, "particle")
    start = context(theory)

    def residuals(values):
        ctx = context(theory, **dict(zip(names, map(float, values))))
        parts = []
        for case in dev:
            target = np.asarray(case["targets"]["sigma_tot_mb"], dtype=float)
            error = np.asarray(case["sigma"]["sigma_tot_mb"], dtype=float)
            predicted = physics.total_cross_section_mb(case["inputs"]["sqrt_s_gev"], case["inputs"]["projectile"] == "pbar", ctx)
            parts.append((np.log10(np.abs(predicted)) - np.log10(target)) / (error / (target * np.log(10.0))))
        return np.concatenate(parts)

    fit = least_squares(residuals, [start.parameters[name] for name in names], x_scale="jac")
    points = fit.fun.size
    rounded = [float(f"{value:.4g}") for value in fit.x]
    print(f"{theory}: {points} dev points, {len(names)} parameters")
    print(f"chi2 at the optimum:          {float(fit.fun @ fit.fun):.2f}")
    print(f"chi2 with four-digit values:  {float(residuals(rounded) @ residuals(rounded)):.2f}")
    for name, value, short in zip(names, fit.x, rounded):
        print(f"  {name:22s} {value:.6g}   ->  {short}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "strong-phenomenology")
