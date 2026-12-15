#!/usr/bin/env python3
"""fluid4d computes its galactic acceleration scale from the two cosmological numbers it shares with status-quo:
a0 = c H0 sqrt(1 - Omega_m) / 2 pi.  How do its galaxy verdicts move when those two numbers are taken from
different, equally defensible cosmological fits?

    python3 review/fluid4d_a0_sensitivity.py
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from review.direct import Direct
from harness import constants

C = constants.CONSTANTS["c"][0]; MPC = 1e6 * constants.CONSTANTS["pc"][0]
t = Direct("fluid4d")
CHOICES = [
    ("joint fit with the distance ladder (declared)", 68.85, 0.295),
    ("joint fit without the ladder (cosmology_fit.md)", 67.816, 0.3099),
    ("Planck 2018 Table 2", 67.36, 0.3153),
    ("provisional values of 03_choose_constitutive_law.py", 68.0, 0.304),
    ("distance ladder H0, DESI Omega_m", 73.5, 0.297),
]
EVALS = ["galaxies/sparc-rotation-curves", "galaxies/sparc-outer-from-inner", "galaxies/sparc-rar-binned", "galaxies/sparc-btfr", "galaxies/kids-lensing-rar"]
print(f"{'H0, Omega_m from':52s} {'a0':>9s}  " + "  ".join(f"{e.split('/')[1][:22]:>22s}" for e in EVALS))
for label, h0, om in CHOICES:
    a0 = C * h0 * 1e3 / MPC * math.sqrt(1 - om) / (2 * math.pi)
    cells = []
    for e in EVALS:
        s = t.score(e, H0_km_s_mpc=h0, Omega_m=om)["all"]
        stat = s["median_case_chi2_per_n"] if "rotation" in e or "outer" in e else s["chi2_per_dof"]
        cells.append(f"{s['verdict']:>8s} {stat:6.2f} ({s['sigma']:5.1f}s)")
    print(f"{label:52s} {a0:9.3e}  " + "  ".join(cells))
