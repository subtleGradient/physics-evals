#!/usr/bin/env python3
"""A check of the two-loop beta functions typed into modules/higgs.py.

    python3 theories/asymptotic-safety/derivations/check_running.py

Buttazzo et al. (2013) give the Standard-Model couplings at the top mass (their NNLO matching) and,
after three-loop running, at the Planck scale.  Both sets are RECALLED FROM MEMORY here (the paper
is not on this machine), so this is a consistency check between two recollections and the typed
beta functions, not a check against the paper.  The two-loop running of modules/higgs.py, started
from the first set, should land on the second to within the size of the three-loop terms.
Nothing here is used by the theory at run time.
"""
import math
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "asymptotic-safety" / "modules"))

import higgs  # noqa: E402

TOP, PLANCK = 173.34, 1.2209e19
AT_TOP = {"g'": 0.35830, "g2": 0.64779, "g3": 1.1666, "y_t": 0.93690, "lambda": 0.12604}      # from memory
AT_PLANCK = {"g'": 0.6154 * math.sqrt(3 / 5), "g2": 0.5057, "g3": 0.4873, "y_t": 0.3825, "lambda": -0.0143}      # from memory


def main():
    solution = solve_ivp(higgs.betas, [math.log(TOP), math.log(PLANCK)], list(AT_TOP.values()), rtol=1e-10, atol=1e-13, dense_output=True)
    print("coupling   at M_Planck, two-loop running here   recalled (three-loop)")
    for name, value in zip(AT_TOP, solution.y[:, -1]):
        print(f"  {name:7s}  {value:+.4f}                              {AT_PLANCK[name]:+.4f}")
    scales = np.linspace(math.log(TOP), math.log(PLANCK), 4000)
    quartic = solution.sol(scales)[4]
    print(f"lambda changes sign at {math.exp(scales[np.argmax(quartic < 0)]):.1e} GeV   (recalled: between 1e9 and 1e11 GeV)")


if __name__ == "__main__":
    main()
