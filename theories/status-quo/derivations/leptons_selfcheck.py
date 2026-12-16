#!/usr/bin/env python3
"""Data-free checks of modules/leptons.py and modules/leptons_g2.py.  Exits non-zero if one fails.

    python3 theories/status-quo/derivations/leptons_selfcheck.py

1. The vacuum-polarization insertion in the one-loop vertex: equal masses give 119/36 - pi^2/3, a heavy loop
   gives (1/45)(m/M)^2, a light loop approaches (1/3) ln(m/m_loop) - 25/36.
2. The Uehling term of the muonic 2P-2S splitting reproduces the values printed in the literature:
   205.0074 meV for hydrogen (arXiv:2205.10076, p.35), 227.635 meV for deuterium (arXiv:1506.01298, p.4).
3. G_F from the boson masses is the exact inverse of particle.w_mass.
4. The tau polarisation on the Z pole, with the photon switched off, equals -[A(1+c^2) + 2Ac]/[(1+c^2) + 2A^2 c]
   integrated over the bin, with A = 2x/(1+x^2), x = 1 - 4 sin^2.
5. The initial-state radiator integrates to 1 + (alpha/pi)(pi^2/3 - 1/2) over all z for an energy-independent
   cross section (the terms in beta cancel), and the lepton-pair cross section without the Z and without
   radiation is the point cross section 86.85 nb GeV^2 / s.  These check the code against the formula in the
   module docstring, which was written from memory; they do not check the formula against a source.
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

import particle          # noqa: E402
import leptons          # noqa: E402
import leptons_g2          # noqa: E402
from harness.constants import CONSTANTS          # noqa: E402

FAILED = []


def check(name, value, expected, tolerance):
    ok = abs(value - expected) <= tolerance
    print(("ok  " if ok else "FAIL"), f"{name}: {value:.10g} (expected {expected:.10g} +- {tolerance:g})")
    if not ok:
        FAILED.append(name)


def main():
    manifests = [yaml.safe_load((ROOT / "theories/status-quo/observables.d" / name).read_text()) for name in ("leptons.yaml", "particle.yaml")]
    ctx = types.SimpleNamespace(constants={name: CONSTANTS[name][0] for m in manifests for name in m["constants"]},
                                parameters={p["name"]: p["value"] for m in manifests for p in m["parameters"]})
    c = ctx.constants
    # 1
    check("vacuum polarization, equal masses", leptons_g2.vacuum_polarization_loop(1.0), 119 / 36 - math.pi ** 2 / 3, 1e-9)
    check("vacuum polarization, heavy loop, times (M/m)^2", leptons_g2.vacuum_polarization_loop(1e-3) * 1e6, 1 / 45, 1e-6)
    ratio = 2.0e4
    check("vacuum polarization, light loop", leptons_g2.vacuum_polarization_loop(ratio), math.log(ratio) / 3 - 25 / 36, 1e-3)
    # 2
    muon = leptons._muon_mev(ctx)
    p = ctx.parameters
    check("Uehling, muonic hydrogen (meV)", leptons.uehling_2p_minus_2s_mev(muon, p["muonic_lamb_p_nuclear_mass_mev"], 1, ctx), 205.0074, 5e-5)
    check("Uehling, muonic deuterium (meV)", leptons.uehling_2p_minus_2s_mev(muon, p["muonic_lamb_d_nuclear_mass_mev"], 1, ctx), 227.635, 5e-4)
    # 3
    w, _ = particle.w_mass(ctx)
    fermi, _ = leptons.fermi_constant_from_boson_masses(w, c["m_Z"], ctx)
    check("G_F recovered from the predicted W mass, ratio", fermi / c["G_F"], 1.0, 1e-9)
    # 4
    sin2 = 0.23
    x = 1 - 4 * sin2
    a = 2 * x / (1 + x * x)
    pole = types.SimpleNamespace(constants=dict(c, G_F=c["G_F"] * 1e6), parameters=ctx.parameters)      # Z amplitude >> photon
    for low, high in [(-1.0, 0.0), (0.0, 1.0), (0.3, 0.7)]:
        one = (high - low) + (high ** 3 - low ** 3) / 3          # integral of 1 + c^2
        two = high ** 2 - low ** 2                               # integral of 2c
        expected = -(a * one + a * two) / (one + a * a * two)
        got = leptons.tau_polarisation_in_bins(c["m_Z"], [low], [high], sin2, pole)[0]
        check(f"pole polarisation in [{low}, {high}]", got, expected, 1e-6)
    # 5
    alpha = c["alpha"]
    check("radiator, integral over all z", leptons.radiator_fold(lambda s: 1.0, 200.0 ** 2, 0.0, ctx), 1 + alpha / math.pi * (math.pi ** 2 / 3 - 0.5), 1e-7)
    no_z = types.SimpleNamespace(constants=dict(c, G_F=0.0), parameters=ctx.parameters)
    forward, backward = leptons.born_forward_backward_pb(100.0 ** 2, sin2, no_z)
    running = (float(particle.alpha_running(100.0 ** 2, ctx)) / alpha) ** 2
    hbarc2_nb = (c["hbar"] * c["c"] / c["eV"] / 1e9) ** 2 * 1e37          # GeV^2 m^2 -> GeV^2 nb
    check("photon alone: sigma s / running^2 (nb GeV^2)", (forward + backward) * 1e-3 * 100.0 ** 2 / running, 4 * math.pi * alpha ** 2 / 3 * hbarc2_nb, 1e-6)
    check("photon alone: asymmetry", (forward - backward) / (forward + backward), 0.0, 1e-12)
    print(f"     (the point cross section is {4 * math.pi * alpha ** 2 / 3 * hbarc2_nb:.3f} nb GeV^2 / s)")
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
