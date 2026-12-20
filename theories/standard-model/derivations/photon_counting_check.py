#!/usr/bin/env python3
"""Checks of modules/photon_counting.py that need no data.  Run:  python3 theories/standard-model/derivations/photon_counting_check.py

  1. the ratios are those of the path-counting argument in evals/quantum/hong-ou-mandel-quantum-dot/README.md;
  2. they do not depend on the interferometer's phase;
  3. the peaks at two and three periods are equal (so any of them serves as the reference).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "modules"))

import photon_counting as pc  # noqa: E402


def ratio(source, arrangement, overlap, peak, first):
    return pc.pulsed_coincidence_ratio({"source": source, "arrangement": arrangement, "overlap": overlap, "peak": peak,
                                        "first_reference_peak": first}, None)["ratio"]


EXPECTED = [
    ("single-emitter-pulsed", "beam-splitter", "identical", 0, 1, 0.0),
    ("single-emitter-pulsed", "beam-splitter", "identical", 1, 1, 1.0),
    ("coherent-pulsed-random-phase", "beam-splitter", "identical", 0, 1, 1.0),
    ("single-emitter-pulsed", "delay-interferometer", "identical", 0, 2, 0.0),
    ("single-emitter-pulsed", "delay-interferometer", "orthogonal", 0, 2, 0.5),
    ("single-emitter-pulsed", "delay-interferometer", "identical", 1, 2, 0.75),
    ("single-emitter-pulsed", "delay-interferometer", "orthogonal", 1, 2, 0.75),
    ("coherent-pulsed-random-phase", "delay-interferometer", "identical", 0, 2, 0.5),
    ("coherent-pulsed-random-phase", "delay-interferometer", "orthogonal", 0, 2, 1.0),
    ("coherent-pulsed-random-phase", "delay-interferometer", "identical", 1, 2, 1.0),
]

if __name__ == "__main__":
    for phase in (0.0, 0.7, 2.1):
        pc.INTERFEROMETER_PHASE = phase
        for *question, expected in EXPECTED:
            got = ratio(*question)
            assert abs(got - expected) < 1e-12, (phase, question, got, expected)
    for source in ("single-emitter-pulsed", "coherent-pulsed-random-phase"):
        for arrangement in ("beam-splitter", "delay-interferometer"):
            two, three = (pc.coincidences(source, arrangement, "identical", delay) for delay in (2, 3))
            assert abs(two - three) < 1e-12, (source, arrangement, two, three)
    print(f"photon_counting: {len(EXPECTED)} ratios at three interferometer phases, and equal far peaks: ok")
