#!/usr/bin/env python3
"""Print the Higgs-mass prediction of modules/higgs.py and the pieces of its uncertainty.

    python3 theories/asymptotic-safety/derivations/higgs_report.py

Uses the harness's constants and the manifest's parameters, exactly as a run does.  No data of an
eval are read.  Run from the repository root.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "asymptotic-safety" / "modules"))

from harness import constants, theory as theory_module  # noqa: E402

import higgs  # noqa: E402


class Context:
    pass


def main():
    manifest = theory_module.load_manifest("asymptotic-safety")
    ctx = Context()
    ctx.constants = constants.select(manifest["constants"])
    ctx.parameters = {parameter["name"]: parameter["value"] for parameter in manifest["parameters"]}
    mass, sigma, parts = higgs.higgs_mass(ctx)
    print(f"m_H = {mass:.2f} +- {sigma:.2f} GeV   (lambda(M_Planck) = 0, two-loop running, tree-level matching of lambda)")
    for name, value in parts.items():
        print(f"  {name:24s} {value:.5g}")


if __name__ == "__main__":
    main()
