#!/usr/bin/env python3
"""How much of the muon anomaly this repository computes itself, against the white paper's pieces.

    python3 theories/status-quo/derivations/leptons_muon_anomaly.py

Prints the low-order pieces computed by modules/leptons_g2.py and modules/particle.py, the typed pieces
(observables.d/leptons.yaml), and the difference.  Nothing here is read at run time.
"""
import math
import pathlib
import sys
import types

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "status-quo" / "modules"))
sys.path.insert(0, str(ROOT))

import leptons_g2          # noqa: E402
from harness.constants import CONSTANTS          # noqa: E402


def context():
    fragment = yaml.safe_load((ROOT / "theories/status-quo/observables.d/leptons.yaml").read_text())
    particle = yaml.safe_load((ROOT / "theories/status-quo/observables.d/particle.yaml").read_text())
    ctx = types.SimpleNamespace()
    ctx.constants = {name: CONSTANTS[name][0] for name in set(fragment["constants"]) | set(particle["constants"])}
    ctx.parameters = {p["name"]: p["value"] for p in fragment["parameters"] + particle["parameters"]}
    return ctx


def main():
    ctx = context()
    import particle          # registers its observables in this process only
    a = ctx.constants["alpha"] / math.pi
    mass = leptons_g2._mev(ctx, "m_mu")
    universal = [k * a ** (n + 1) for n, k in enumerate(particle.qed_universal_coefficients(ctx))]
    _, pieces = leptons_g2.muon_anomaly_mass_dependent(mass, ctx)
    p = ctx.parameters
    print("computed here, in units of 1e-11")
    for n, value in enumerate(universal):
        print(f"  universal QED, {n + 1} loop(s){'' if n < 3 else ' (coefficient typed, see particle.yaml)'}: {value / 1e-11:18.3f}")
    for name, value in pieces.items():
        print(f"  {name:32s}: {value / 1e-11:18.3f}")
    qed_here = sum(universal) + pieces["electron loop, two loops"] + pieces["tau loop, two loops"]
    print(f"QED computed here        : {qed_here / 1e-11:16.3f}")
    print(f"QED, white paper         : {p['muon_anomaly_qed_e11']:16.3f}   (difference {p['muon_anomaly_qed_e11'] - qed_here / 1e-11:.1f}: "
          "the mass-dependent three-loop and higher terms, not computed here)")
    print(f"electroweak, one loop    : {pieces['W and Z, one loop'] / 1e-11:16.3f}")
    print(f"electroweak, white paper : {p['muon_anomaly_ew_e11']:16.3f}   (two loops)")
    names = ["qed", "ew", "hvp_lo", "hvp_nlo", "hvp_nnlo", "hlbl"]
    total = sum(p[f"muon_anomaly_{name}_e11"] for name in names)
    sigma = math.sqrt(sum(p[f"muon_anomaly_{name}_sigma_e11"] ** 2 for name in names))
    print(f"sum of the typed pieces  : {total:16.1f} +- {sigma:.1f}   (white paper prints 116 592 033(62))")
    print(f"two-loop coefficient of the electron loop, A2(m_mu/m_e) = {leptons_g2.vacuum_polarization_loop(mass / leptons_g2._mev(ctx, 'm_e')):.7f}")


if __name__ == "__main__":
    main()
