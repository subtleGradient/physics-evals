#!/usr/bin/env python3
"""The proton lifetime of minimal SU(5) by two routes.  Not readable at run time; prints a report.

    python3 theories/su5-gut/derivations/proton_lifetime_report.py

Route A (the row's, modules/proton_decay.py): the scale M where alpha_1 and alpha_2 meet, given alpha
and the weak mixing angle at the Z mass; the strong coupling is then a prediction (about 0.07).
Route B (historical): the scale where all three meet, given alpha and the strong coupling at the Z
mass; the weak mixing angle is then a prediction.  The strong coupling is read from the data file of
the unification eval; the row itself must not carry it, because it is scored on predicting it.

Both use Gamma ~ alpha_GUT^2 m_p^5 / M^4 (hep-ph/0601023, Eq. 33).
"""
import math
import sys
from pathlib import Path

import yaml
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "su5-gut" / "modules"))
sys.path.insert(0, str(ROOT))
import unification  # noqa: E402
from harness.constants import CONSTANTS  # noqa: E402

typed = yaml.safe_load((ROOT / "data/pdg-rpp-typed/gauge_couplings_mz.yaml").read_text())["values"]
ALPHA = 1 / typed["alpha_inverse_msbar_mz"]["value"]
SINE2 = typed["sin2_theta_w_msbar_mz"]["value"]
ALPHA_S = typed["alpha_s_mz_world_average"]["value"]
M_Z = CONSTANTS["m_Z"][0]
GEV = CONSTANTS["eV"][0] * 1e9
PROTON_GEV = CONSTANTS["m_p"][0] * CONSTANTS["c"][0] ** 2 / GEV
SECONDS_PER_GEV = CONSTANTS["hbar"][0] / GEV
YEAR = CONSTANTS["julian_year"][0]


def coupling_at(scale, sine2, alpha_s, two_loop):
    start = [3 / 5 * (1 - sine2) / ALPHA, sine2 / ALPHA, 1 / alpha_s]
    solution = solve_ivp(unification.slopes(unification.STANDARD_MODEL, two_loop), [math.log(M_Z), math.log(scale)], start,
                         rtol=1e-10, atol=1e-12)
    return 1 / solution.y[0, -1]


def lifetime_years(scale, alpha_gut):
    return SECONDS_PER_GEV / (alpha_gut ** 2 * PROTON_GEV ** 5 / scale ** 4) / YEAR


def route_a(two_loop):
    inputs = {"alpha_inverse_mz": 1 / ALPHA, "sin2_theta_w_mz": SINE2, "z_mass_gev": M_Z}
    alpha_s, scale = unification.unified_alpha_s(inputs, None, two_loop=two_loop)
    return scale, coupling_at(scale, SINE2, alpha_s, two_loop), alpha_s


def route_b(two_loop):
    segments = [(M_Z, unification.HIGHEST_SCALE_GEV, unification.STANDARD_MODEL)]

    def miss(sine2):
        return unification.mismatch(ALPHA_S, 3 / 5 * (1 - sine2) / ALPHA, sine2 / ALPHA, segments, two_loop)[0]
    sine2 = brentq(miss, 0.195, 0.26, xtol=1e-10)     # outside this range the first two do not meet below the Planck scale
    scale = unification.mismatch(ALPHA_S, 3 / 5 * (1 - sine2) / ALPHA, sine2 / ALPHA, segments, two_loop)[1]
    return scale, coupling_at(scale, sine2, ALPHA_S, two_loop), sine2


if __name__ == "__main__":
    for label, route, third in (("A: alpha and sin^2(theta_W) given", route_a, "alpha_s(M_Z) predicted"),
                                ("B: alpha and alpha_s given (historical)", route_b, "sin^2(theta_W) predicted")):
        for two_loop in (False, True):
            scale, alpha_gut, predicted = route(two_loop)
            print(f"route {label}, {'two' if two_loop else 'one'} loop: M = {scale:.3e} GeV, 1/alpha_GUT = {1 / alpha_gut:.2f}, "
                  f"{third} = {predicted:.4f}, lifetime = {lifetime_years(scale, alpha_gut):.2e} years")
