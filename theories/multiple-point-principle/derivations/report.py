#!/usr/bin/env python3
"""Print the top and Higgs masses of modules/criticality.py and the pieces of their uncertainties.

    python3 theories/multiple-point-principle/derivations/report.py

Uses the harness's constants and the manifest's parameters, exactly as a run does.  No data of an
eval are read.  Run from the repository root.
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
os.environ.setdefault("PE_THEORIES", str(ROOT / "theories"))
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "multiple-point-principle" / "modules"))

from harness import constants, theory as theory_module  # noqa: E402

import criticality  # noqa: E402


class Context:
    pass


def main():
    manifest = theory_module.load_manifest("multiple-point-principle")
    ctx = Context()
    ctx.constants = constants.select(manifest["constants"])
    ctx.parameters = {parameter["name"]: parameter["value"] for parameter in manifest["parameters"]}
    for name, (mass, sigma, parts) in criticality.prediction(ctx).items():
        print(f"m_{name} = {mass:.2f} +- {sigma:.2f} GeV")
        for part, value in parts.items():
            print(f"    {part:38s} {value:.3f}")


if __name__ == "__main__":
    main()
