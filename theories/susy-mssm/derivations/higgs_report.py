#!/usr/bin/env python3
"""Print the light-Higgs-mass range of modules/higgs.py at the declared benchmark.

    python3 theories/susy-mssm/derivations/higgs_report.py

Uses the harness's constants and the manifest's parameters, exactly as a run does.  No data of an
eval are read.  Run from the repository root.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "susy-mssm" / "modules"))

from harness import constants, theory as theory_module  # noqa: E402

import higgs  # noqa: E402


class Context:
    pass


def main():
    manifest = theory_module.load_manifest("susy-mssm")
    ctx = Context()
    ctx.constants = constants.select(manifest["constants"])
    ctx.parameters = {parameter["name"]: parameter["value"] for parameter in manifest["parameters"]}
    mass, sigma, parts = higgs.prediction(ctx)
    print(f"m_h = {mass:.1f} +- {sigma:.1f} GeV   (midpoint and half-range of the stop mixing, leading one-loop)")
    for name, value in parts.items():
        print(f"  {name:28s} {value:.2f}")
    for scale in (500, 1000, 2000, 5000, 10000):
        ctx.parameters["stop_mass_scale_gev"] = scale
        mass, sigma, parts = higgs.prediction(ctx)
        print(f"  M_S = {scale:6d} GeV:  no mixing {parts['no mixing']:.1f}   maximal mixing {parts['maximal mixing']:.1f}")


if __name__ == "__main__":
    main()
