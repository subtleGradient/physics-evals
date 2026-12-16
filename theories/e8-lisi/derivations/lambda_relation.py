#!/usr/bin/env python3
"""The number quoted in the README: the paper's relation Lambda = (3/4) phi^2 read with the electroweak Higgs value.

    python3 theories/e8-lisi/derivations/lambda_relation.py        (from the repository root)

Not an answer of the row: the author does not make this evaluation (see README).
"""
import math
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from harness.constants import CONSTANTS  # noqa: E402

c, hbar, eV, pc = (CONSTANTS[name][0] for name in ("c", "hbar", "eV", "pc"))
fermi = CONSTANTS["G_F"][0]                                   # GeV^-2
higgs_value_gev = (math.sqrt(2) * fermi) ** -0.5              # 246.22 GeV
per_metre = higgs_value_gev * 1e9 * eV / (hbar * c)
relation = 0.75 * per_metre ** 2

planck = yaml.safe_load((ROOT / "data/qg-programmes/dark_energy_density.yaml").read_text())["planck2018"]["numbers"]
rate = planck["hubble_constant_km_s_mpc"]["value"] * 1e3 / (1e6 * pc)
observed = 3 * planck["omega_lambda"]["value"] * rate ** 2 / c ** 2

print(f"Higgs value {higgs_value_gev:.2f} GeV;  (3/4) phi^2 = {relation:.3g} m^-2;  observed Lambda = {observed:.3g} m^-2;  "
      f"ratio 10^{math.log10(relation / observed):.1f}")
