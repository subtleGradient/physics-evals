#!/usr/bin/env python3
"""Check modules/external_field.py against Table 4 of Banik et al. 2024 (arXiv:2311.03436).

    python3 theories/mond/derivations/check_external_field.py

The table prints the enhancement eta of the radial gravity inside a wide binary for an external field of
1.785 a0, for two field equations and three interpolating functions.  The module must reproduce all six
to the printed digits.  The table is not read by any theory at run time (derivations/ is outside the sandbox).
"""
import math
import sys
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
    return 0 if worst < 1.0e-4 else 1


if __name__ == "__main__":
    sys.exit(main())
