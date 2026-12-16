#!/usr/bin/env python3
"""The status quo's muonic Lamb shift for every case of atomic/muonic-lamb-shift, and for one radius that is not a case.

    python3 theories/status-quo/derivations/leptons_muonic_cases.py

Prints, for the six cases and for the 2011 spectroscopic proton radius (contained in the 2022 value, hence
not a case), the typed-theory answer, the residual against the measured splitting in units of the eval's
error, and the leading-order answer computed here.  The README of the eval quotes this table.  Nothing here
is read at run time.
"""
import importlib.util
import math
import pathlib
import sys
import types

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "status-quo" / "modules"))
sys.path.insert(0, str(ROOT))

import leptons          # noqa: E402
from harness.constants import CONSTANTS          # noqa: E402


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class DataOnly:
    def data(self, relative):
        return ROOT / "data" / relative

    def pack_module(self, name="_shared"):
        return load(ROOT / "evals/atomic" / f"{name}.py", name)


def main():
    build = load(ROOT / "evals/atomic/muonic-lamb-shift/build.py", "build")
    extra = [("muH-spectroscopy-2011 (no case)", "proton", "lamb_shift_muH", "rp_h_spectroscopy_2016", "hydrogen spectroscopy as of 2011")]
    build.CASES = build.CASES + extra
    fragment = yaml.safe_load((ROOT / "theories/status-quo/observables.d/leptons.yaml").read_text())
    ctx = types.SimpleNamespace(constants={name: CONSTANTS[name][0] for name in fragment["constants"]},
                                parameters={p["name"]: p["value"] for p in fragment["parameters"]})
    print(f"{'case':32s} {'r (fm)':>16s} {'typed theory':>13s} {'residual':>9s} {'sigma':>7s} {'z':>6s} {'leading order':>14s} {'residual':>9s}")
    for case in build.build(DataOnly())["cases"]:
        q = case["inputs"]
        answer, _ = leptons.muonic_lamb_shift(q, ctx)
        leading = leptons.leading_order_mev(q["lepton_mass_mev"], q["nuclear_mass_mev"], q["nuclear_charge"], q["nuclear_charge_radius_fm"], ctx)
        target, sigma = case["targets"]["lamb_shift_mev"], case["sigma"]["lamb_shift_mev"]
        value = answer["lamb_shift_mev"]
        print(f"{case['id']:32s} {q['nuclear_charge_radius_fm']:8.4f}+-{case['meta']['radius_sigma_fm']:.4f} {value:13.4f} {target - value:+9.4f} "
              f"{sigma:7.4f} {(target - value) / sigma:+6.2f} {leading:14.3f} {target - leading:+9.3f}")


if __name__ == "__main__":
    main()
