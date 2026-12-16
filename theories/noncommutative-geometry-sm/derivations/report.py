#!/usr/bin/env python3
"""Print the numbers quoted in the README.  Run from the repository root:

    python3 theories/noncommutative-geometry-sm/derivations/report.py
"""
import importlib.util
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT))
from harness.constants import CONSTANTS  # noqa: E402

spec = importlib.util.spec_from_file_location("spectral_action", ROOT / "theories/noncommutative-geometry-sm/modules/spectral_action.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
manifest = yaml.safe_load((ROOT / "theories/noncommutative-geometry-sm/theory.yaml").read_text())


class Ctx:
    constants = {name: CONSTANTS[name][0] for name in manifest["constants"]}
    parameters = {p["name"]: p["value"] for p in manifest["parameters"]}


gauge, span, vev = module.setting(Ctx)
up = module.run(gauge + [0.0, 0.0], 0.0, span)
print(f"t = log(Lambda/M_Z) = {span:.2f} (paper: 34.6);  g3(Lambda) = {up[2]:.4f} (paper: 0.517);  v = {vev:.2f} GeV")
print(f"lambda(Lambda) = {4 / 3 * up[2] ** 2:.4f} (paper: 0.356)")
for case in module.QUARTIC_AT_UNIFICATION:
    print(f"{case:22s}: m_H = {module.higgs_mass(Ctx, case):.1f} GeV,  top mass from the Yukawa relation = {module.top_mass_from_relation(Ctx, case):.1f} GeV")
