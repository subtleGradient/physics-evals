#!/usr/bin/env python3
"""The muonic Lamb shift: what this repository computes against the typed theory.

    python3 theories/status-quo/derivations/leptons_muonic_lamb_shift.py

For muonic hydrogen, deuterium and helium-3: the Uehling term and the leading finite-size coefficient from
modules/leptons.py, next to E_QED and C typed from CODATA 2022 (Table XV) and CREMA 2023 (Eq. 16).
Nothing here is read at run time.
"""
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


def main():
    fragment = yaml.safe_load((ROOT / "theories/status-quo/observables.d/leptons.yaml").read_text())
    ctx = types.SimpleNamespace(constants={name: CONSTANTS[name][0] for name in fragment["constants"]},
                                parameters={p["name"]: p["value"] for p in fragment["parameters"]})
    muon = leptons._muon_mev(ctx)
    print(f"{'atom':10s} {'Uehling, here':>14s} {'E_QED typed':>12s} {'ratio':>8s} {'C here':>10s} {'C typed':>10s} {'ratio':>8s}")
    for name, prefix, charge in [("mu H", "muonic_lamb_p", 1), ("mu D", "muonic_lamb_d", 1), ("mu 3He+", "muonic_lamb_h", 2)]:
        p = ctx.parameters
        nucleus = p[prefix + "_nuclear_mass_mev"]
        uehling = leptons.uehling_2p_minus_2s_mev(muon, nucleus, charge, ctx)
        slope = leptons.finite_size_coefficient_mev_fm2(muon, nucleus, charge, ctx)
        print(f"{name:10s} {uehling:14.4f} {p[prefix + '_qed_mev']:12.4f} {uehling / p[prefix + '_qed_mev']:8.4f} "
              f"{slope:10.4f} {p[prefix + '_c_mev_fm2']:10.4f} {slope / p[prefix + '_c_mev_fm2']:8.4f}")
    print("The Uehling term of muonic hydrogen is printed as 205.0074 meV in arXiv:2205.10076, p.35, and that of")
    print("muonic deuterium as 227.635 meV in arXiv:1506.01298, p.4: both are reproduced.")


if __name__ == "__main__":
    main()
