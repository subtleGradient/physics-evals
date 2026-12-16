#!/usr/bin/env python3
"""Print what modules/unification.py answers for the eval's inputs, at one and two loops, for several superpartner scales.

    python3 theories/susy-gut/derivations/unification_report.py

The inputs are read from data/pdg-rpp-typed/gauge_couplings_mz.yaml (the two couplings only; the
target is not read).  Nothing is fitted.  Run from the repository root.
"""
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "susy-gut" / "modules"))

from harness import constants, theory as theory_module  # noqa: E402

import unification  # noqa: E402


class Context:
    pass


def main():
    manifest = theory_module.load_manifest("susy-gut")
    ctx = Context()
    ctx.constants = constants.select(manifest["constants"])
    ctx.parameters = {parameter["name"]: parameter["value"] for parameter in manifest["parameters"]}
    typed = yaml.safe_load((ROOT / "data" / "pdg-rpp-typed" / "gauge_couplings_mz.yaml").read_text(encoding="utf-8"))["values"]
    inputs = {"alpha_inverse_mz": typed["alpha_inverse_msbar_mz"]["value"], "sin2_theta_w_mz": typed["sin2_theta_w_msbar_mz"]["value"],
              "z_mass_gev": ctx.constants.get("m_Z", 91.188)}
    for scale in (ctx.constants.get("m_Z", 91.188), 300, 1000, 3000, 10000):
        ctx.parameters["superpartner_mass_scale_gev"] = scale
        two, meeting = unification.unified_alpha_s(inputs, ctx, two_loop=True)
        one, _ = unification.unified_alpha_s(inputs, ctx, two_loop=False)
        print(f"M_S = {scale:8.1f} GeV:  alpha_s(M_Z) = {two:.4f} at two loops, {one:.4f} at one loop;  couplings meet at {meeting:.2e} GeV")


if __name__ == "__main__":
    main()
