#!/usr/bin/env python3
"""The muon lifetime from M_W and M_Z: checks of modules/leptons.py against modules/particle.py.

    python3 theories/status-quo/derivations/leptons_muon_lifetime.py

1. fermi_constant_from_boson_masses is the inverse of particle.w_mass: fed the W mass that w_mass predicts
   from the measured G_F, it returns the measured G_F.
2. The lifetime for the PDG W mass, for the CDF II W mass, and at tree level (Delta r = 0).
Nothing here is read at run time.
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

import particle          # noqa: E402  (registers its observables in this process only)
import leptons          # noqa: E402
from harness.constants import CONSTANTS          # noqa: E402


def main():
    manifests = [yaml.safe_load((ROOT / "theories/status-quo/observables.d" / name).read_text()) for name in ("leptons.yaml", "particle.yaml")]
    ctx = types.SimpleNamespace(constants={name: CONSTANTS[name][0] for m in manifests for name in m["constants"]},
                                parameters={p["name"]: p["value"] for m in manifests for p in m["parameters"]})
    c = ctx.constants
    predicted_w, _ = particle.w_mass(ctx)
    back, relative = leptons.fermi_constant_from_boson_masses(predicted_w, c["m_Z"], ctx)
    print(f"W mass predicted from G_F: {predicted_w:.4f} GeV; G_F recovered from it: {back:.7e} (measured {c['G_F']:.7e}, ratio {back / c['G_F']:.9f})")
    to_mev = c["c"] ** 2 / c["eV"] / 1e6
    question = {"parent_mass_mev": c["m_mu"] * to_mev, "daughter_mass_mev": c["m_e"] * to_mev, "z_mass_gev": c["m_Z"]}
    for label, w in [("PDG 2025 W mass 80.3692", 80.3692), ("CDF II W mass 80.4335", 80.4335)]:
        answer, extras = leptons.lifetime_from_boson_masses(dict(question, w_mass_gev=w), ctx)
        fermi, _ = leptons.fermi_constant_from_boson_masses(w, c["m_Z"], ctx)
        print(f"{label}: G_F = {fermi:.6e} GeV^-2, lifetime = {answer['mean_life_s'] * 1e6:.5f} +- {extras['sigma']['mean_life_s'] * 1e6:.5f} microseconds")
    cos2 = (80.3692 / c["m_Z"]) ** 2
    tree = math.pi * c["alpha"] / (math.sqrt(2) * 80.3692 ** 2 * (1 - cos2))
    print(f"tree level (Delta r = 0): G_F = {tree:.6e}, lifetime longer than with the measured G_F by the factor {(c['G_F'] / tree) ** 2:.4f}")


if __name__ == "__main__":
    main()
