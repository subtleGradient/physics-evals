#!/usr/bin/env python3
"""Is fluid4d's better Tully-Fisher score than mond's owed to the theory or to which inputs the implementation reads?

Both theories use the same response nu(y) = 1/(1 - exp(-sqrt y)).  theories/mond answers galaxy.tully_fisher
with the asymptotic formula V^4 = a0 G M (inputs: the two masses).  theories/fluid4d answers it with the
local law at the outermost measured radius (inputs: radius_outer_kpc, v_baryon_outer_kms).  Score both
readings at both values of a0 with the harness's own scorer.

Run from the repository root:  python3 review/btfr_same_law_two_readings.py
"""
import math, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from harness import constants, evalspec, scoring

KPC = 1e3 * constants.CONSTANTS["pc"][0]
GM_SUN = constants.CONSTANTS["GM_sun"][0]
nu = lambda y: 1.0 / -np.expm1(-np.sqrt(y))

def asymptotic(inputs, a0):
    return (a0 * GM_SUN * (inputs["stellar_mass_msun"] + inputs["gas_mass_msun"])) ** 0.25 / 1e3

def local(inputs, a0):
    r = inputs["radius_outer_kpc"] * KPC
    v2 = (inputs["v_baryon_outer_kms"] * 1e3) ** 2
    return math.sqrt(nu(v2 / r / a0) * v2) / 1e3

ev = evalspec.load("galaxies/sparc-btfr")
print(f"{'reading':12s} {'a0':>9s} {'all chi2/dof':>12s} {'verdict':>8s} {'holdout':>8s} {'closeness':>9s}")
for label, a0 in (("mond fitted", 1.1e-10), ("fluid4d tie", 8.94e-11), ("1.3e-10", 1.3e-10), ("1.6e-10", 1.6e-10)):
    for name, f in (("asymptotic", asymptotic), ("local", local)):
        ans = {c["id"]: {"outputs": {"v_flat_kms": f(c["inputs"], a0)}} for c in ev.cases}
        s = scoring.score_eval(ev, ans)
        print(f"{name:12s} {a0:9.2e} {s['all']['chi2_per_dof']:12.2f} {s['all']['verdict']:>8s} {s['holdout']['chi2_per_dof']:8.2f} {100*s['all']['closeness']:8.1f}%   ({label})")
