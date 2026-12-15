#!/usr/bin/env python3
"""Choose the galactic constitutive law (postulate P6) on the dev split, and record the choice.

Candidates for the response nu(y), y = g_N / a0, of the medium to the Newtonian
field of the visible matter (g = nu g_N):

  additive   nu = 1 + y^-1/2                    phonon force added to Newton (superfluid dark matter; also
                                                 the point-mass limit of Verlinde's elastic response)
  simple     nu = 1/2 + sqrt(1/4 + 1/y)         the "simple" interpolating function
  standard   nu = sqrt(1/2 + sqrt(1/4 + 1/y^2)) the "standard" interpolating function
  bose       nu = 1 / (1 - exp(-sqrt(y)))       a Bose factor in sqrt(y); the fitting function of
                                                 McGaugh, Lelli & Schombert 2016

and for the scale a0: fitted, or tied to the expansion with no free number:

  lambda     a0 = c^2 sqrt(Lambda/3) / 2 pi = c H0 sqrt(1 - Omega_m) / 2 pi
  hubble     a0 = c H0 / 2 pi
  verlinde   a0 = c H0 / 6

Run from the repository root:  python3 theories/fluid4d/derivations/03_choose_constitutive_law.py
Only the dev split of galaxies/sparc-rotation-curves is read.  The solar-system
column is the extra sunward acceleration each law implies at Saturn's orbit,
(nu - 1) g_N, to be compared with planetary-ephemeris bounds (gravity pack).
"""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from harness import constants, evalspec, scoring  # noqa: E402

C = constants.CONSTANTS["c"][0]
KPC = 1e3 * constants.CONSTANTS["pc"][0]
MPC = 1e6 * constants.CONSTANTS["pc"][0]

LAWS = {
    "additive": lambda y: 1.0 + y ** -0.5,
    "simple": lambda y: 0.5 + np.sqrt(0.25 + 1.0 / y),
    "standard": lambda y: np.sqrt(0.5 + np.sqrt(0.25 + 1.0 / y ** 2)),
    "bose": lambda y: 1.0 / -np.expm1(-np.sqrt(y)),
}


def tied_scales(h0_km_s_mpc, omega_m):
    h0 = h0_km_s_mpc * 1e3 / MPC
    return {"lambda": C * h0 * math.sqrt(1.0 - omega_m) / (2.0 * math.pi),
            "hubble": C * h0 / (2.0 * math.pi), "verlinde": C * h0 / 6.0}


def predict(inputs, law, a0):
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    squared = (gas * np.abs(gas) + inputs["upsilon_disk"] * disk * np.abs(disk)
               + inputs["upsilon_bulge"] * bulge * np.abs(bulge)) * 1e6            # m^2/s^2
    radius = np.asarray(inputs["radius_kpc"], dtype=float) * KPC
    g_newton = np.abs(squared) / radius
    boosted = squared * LAWS[law](np.maximum(g_newton / a0, 1e-12))
    return np.sqrt(np.maximum(boosted, 1e6)) / 1e3                                   # km/s, floor 1 km/s


def chi2(evaluation, law, a0, split="dev"):
    answers = {case["id"]: {"outputs": {"v_circ_kms": predict(case["inputs"], law, a0).tolist()}} for case in evaluation.cases}
    score = scoring.score_eval(evaluation, answers)[split]
    return score["chi2"], score["dof"], score["closeness"]


def main():
    evaluation = evalspec.load("galaxies/sparc-rotation-curves")
    h0, omega_m = 68.0, 0.31        # provisional; the theory reads its own declared parameters at run time
    if len(sys.argv) == 3:
        h0, omega_m = float(sys.argv[1]), float(sys.argv[2])
    tied = tied_scales(h0, omega_m)
    g_saturn = constants.CONSTANTS["GM_sun"][0] / (9.58 * constants.CONSTANTS["au"][0]) ** 2
    print(f"dev split of galaxies/sparc-rotation-curves; H0 = {h0}, Omega_m = {omega_m}")
    print(f"tied scales: lambda {tied['lambda']:.3e}, hubble {tied['hubble']:.3e}, verlinde {tied['verlinde']:.3e} m/s^2; g_N at Saturn {g_saturn:.2e}")
    print(f"{'law':10s} {'a0':>10s} {'value m/s2':>11s} {'chi2/dof':>9s} {'closeness':>9s} {'extra accel. at Saturn':>24s}")
    grid = np.geomspace(0.4e-10, 3e-10, 41)
    for law in LAWS:
        fits = [(chi2(evaluation, law, a0)[0], a0) for a0 in grid]
        best_chi2, best_a0 = min(fits)
        rows = [("fitted", best_a0)] + list(tied.items())
        for label, a0 in rows:
            value, dof, closeness = chi2(evaluation, law, a0)
            extra = (LAWS[law](g_saturn / a0) - 1.0) * g_saturn
            print(f"{law:10s} {label:>10s} {a0:11.3e} {value / dof:9.2f} {100 * closeness:8.1f}% {extra:24.2e}")
    value, dof, closeness = chi2(evaluation, "bose", 1e-30)
    print(f"{'newton':10s} {'-':>10s} {'-':>11s} {value / dof:9.2f} {100 * closeness:8.1f}%")


if __name__ == "__main__":
    main()
