#!/usr/bin/env python3
"""Check modules/external_field.py against Table 4 of Banik et al. 2024 (arXiv:2311.03436) and against
Tables B1 and 2 of Hees et al. 2015 (arXiv:1510.01369).

    python3 theories/mond/derivations/check_external_field.py

The table prints the enhancement eta of the radial gravity inside a wide binary for an external field of
1.785 a0, for two field equations and three interpolating functions.  The module must reproduce all six
to the printed digits.  The second paper prints Milgrom's
quadrupole parameter q on a grid of external fields (two significant digits) and, in its Table 2, the Q2 that
follows for the Sun.  The tables are not read by any theory at run time (derivations/ is outside the sandbox).
"""
import math
import sys

import numpy as np
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "theories" / "mond" / "modules"))
import external_field  # noqa: E402

FUNCTIONS = {
    "simple": lambda y: 0.5 + math.sqrt(0.25 + 1.0 / y),                     # mu(x) = x / (1 + x)
    "mls": lambda y: 1.0 / (1.0 - math.exp(-math.sqrt(y))),                  # the function of theories/mond
    "standard": lambda y: math.sqrt(0.5 + math.sqrt(0.25 + 1.0 / y ** 2)),   # mu(x) = x / sqrt(1 + x^2)
}
EQUATIONS = {"qumond": external_field.boost_quasilinear, "aqual": external_field.boost_aquadratic}


def main():
    table = yaml.safe_load((ROOT / "data/modified-gravity-tests/theory_coefficients.yaml").read_text(encoding="utf-8"))["banik2024_table4"]["numbers"]
    field = table["external_field_in_a0"]["value"]
    worst = 0.0
    for equation, boost in EQUATIONS.items():
        for name, nu in FUNCTIONS.items():
            printed = table[f"eta_{equation}_{name}"]["value"]
            computed = boost(nu, field)
            worst = max(worst, abs(computed - printed))
            print(f"{equation:7s} {name:9s} printed {printed:.4f}  computed {computed:.4f}")
    print(f"largest difference {worst:.1e}")
    document = yaml.safe_load((ROOT / "data/modified-gravity-tests/theory_coefficients.yaml").read_text(encoding="utf-8"))
    hees = document["hees2015_tables"]["numbers"]
    grid = [1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0]
    families = {
        "q_nuhat1": lambda y: 1.0 / (-np.expm1(-np.sqrt(y))),
        "q_nu2": lambda y: np.sqrt(0.5 + np.sqrt(0.25 + 1.0 / np.asarray(y, dtype=float) ** 2)),
        "q_nubar2": lambda y: (-np.expm1(-np.asarray(y, dtype=float) ** 2)) ** -0.25 + 0.75 * np.exp(-np.asarray(y, dtype=float) ** 2),
    }
    worst_q = 0.0
    for name, nu in families.items():
        computed = [-external_field.quadrupole_parameter(nu, eta) for eta in grid]
        printed = hees[name]["value"]
        worst_q = max(worst_q, max(abs(c / p - 1.0) for c, p in zip(computed, printed)))
        print(name, "printed ", " ".join(f"{p:.3f}" for p in printed))
        print(name, "computed", " ".join(f"{c:.3f}" for c in computed))
    print(f"largest relative difference in q {worst_q:.1e} (the table has two digits)")
    a0, _, eta, minus_q, q2, eta_high, minus_q_high, q2_high = hees["table2_nuhat1_row"]["value"]
    gm_sun = 1.3271244e20
    for field, q_printed, q2_printed in ((1.9e-10, minus_q, q2), (2.4e-10, minus_q_high, q2_high)):
        value = external_field.quadrupole_s2(families["q_nuhat1"], field, a0 * 1e-10, gm_sun)
        minus_q_computed = -external_field.quadrupole_parameter(families["q_nuhat1"], field / (a0 * 1e-10))
        print(f"Table 2, nu-hat_1, g_e = {field:.1e}: -q printed {q_printed / 100:.3f} computed {minus_q_computed:.3f}; "
              f"Q2 printed {q2_printed:.0f}e-27 computed {value / 1e-27:.1f}e-27")
    return 0 if worst < 1.0e-4 and worst_q < 0.06 else 1


if __name__ == "__main__":
    sys.exit(main())
