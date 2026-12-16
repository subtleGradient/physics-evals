"""Checks of the evals built on the Zenodo records of upload folder 17 (hom-quantum-dot, bell-innsbruck-raw).

    python3 -m unittest evals/quantum/tests/test_zenodo_records.py

They check the coincidence formulas against a direct simulation of independent particles, the limits of the
quantum formula, the recomputation of the Innsbruck run against the experimenters' own evaluation file in the
record, and the typed number against the PDF.  Tests that need the owner's uploads are skipped without them.
"""
import importlib.util
import random
import re
import subprocess
import sys
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))

from harness import evalspec, paths  # noqa: E402

PACK = Path(__file__).resolve().parents[1]
RECORDS = paths.uploads_root() / "17_zenodo-quantum-foundations-data"


def module(path, name):
    import pe_theory
    pe_theory._REGISTRY.clear()
    spec = importlib.util.spec_from_file_location(name, path)
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


def inputs(g, b1, b2, rg, rb1, rb2, rc, rs):
    return {"pulse_period_ns": 12.5, "hbt_zero_delay_fraction": g, "hbt_one_period_fraction": b1, "hbt_two_period_fraction": b2,
            "reference_hbt_zero_delay_fraction": rg, "reference_hbt_one_period_fraction": rb1, "reference_hbt_two_period_fraction": rb2,
            "reference_zero_delay_fraction": rc, "reference_one_period_fraction": rs}


def simulate_particles(pairs_probability, short_arm_probability, pulses, seed):
    """Independent particles through an interferometer with a one-period delay: each pulse holds one particle,
    or two with the given probability; each takes the short arm with the given probability and then either
    detector.  Returns the coincidence counts between the two detectors at slot differences 0, 1, 2 and 5, and
    the same behind a single beam splitter."""
    rng = random.Random(seed)
    slots_interferometer, slots_single = {}, {}
    for pulse in range(pulses):
        for _ in range(2 if rng.random() < pairs_probability else 1):
            slot = pulse if rng.random() < short_arm_probability else pulse + 1
            slots_interferometer.setdefault(slot, []).append(rng.randrange(2))
            slots_single.setdefault(pulse, []).append(rng.randrange(2))

    def coincidences(slots, difference):
        total = 0
        for slot, detectors in slots.items():
            others = slots.get(slot + difference, [])
            if difference == 0:
                total += sum(1 for i, a in enumerate(detectors) for j, b in enumerate(detectors) if i != j and a == 0 and b == 1)
            else:
                total += sum(1 for a in detectors for b in others if a != b)
        return total

    return ({d: coincidences(slots_interferometer, d) for d in (0, 1, 2, 5)}, {d: coincidences(slots_single, d) for d in (0, 1, 2, 5)})


class PulseTrainFormulas(unittest.TestCase):
    def test_particle_formula_against_simulation(self):
        particles = module(ROOT / "theories" / "classical-particle" / "modules" / "coincidences.py", "zr_particles")
        interferometer, single = simulate_particles(0.15, 0.62, 400000, seed=5)
        # fractions over the far level; at slot difference d != 0 both orderings of the detectors were counted, at 0 one
        hbt = {d: (2 if d == 0 else 1) * single[d] / single[5] for d in (0, 1, 2)}
        measured = {d: (2 if d == 0 else 1) * interferometer[d] / interferometer[5] for d in (0, 1)}
        # the particle picture, told the simulated light and (as reference) the simulated one-period fraction
        answer = particles.pulse_train_interference(inputs(hbt[0], hbt[1], hbt[2], hbt[0], hbt[1], hbt[2], 0.0, measured[1]), None)
        self.assertAlmostEqual(answer["one_period_fraction"], measured[1], delta=1e-9)      # it is the reference itself
        # the balance of the arms is recovered from the reference with the simulation's noise amplified: a loose bound
        self.assertAlmostEqual(answer["zero_delay_fraction"], measured[0], delta=0.03)
        # the formulas themselves, with the balance the simulation was given
        u = 0.62 * 0.38
        self.assertAlmostEqual(measured[1], (1 - 2 * u) * hbt[1] + u * (hbt[0] + hbt[2]), delta=0.01)
        self.assertAlmostEqual(measured[0], (1 - 2 * u) * hbt[0] + 2 * u * hbt[1], delta=0.01)

    def test_quantum_limits(self):
        quantum = module(ROOT / "theories" / "status-quo" / "modules" / "zenodo_quantum.py", "zr_quantum")
        # one photon per pulse, equal arms: side peaks 3/4; the zero-delay peak repeats the reference
        answer = quantum.pulse_train_interference(inputs(0.0, 1.0, 1.0, 0.0, 1.0, 1.0, 0.03, 0.75), None)
        self.assertAlmostEqual(answer["one_period_fraction"], 0.75)
        self.assertAlmostEqual(answer["zero_delay_fraction"], 0.03)
        # distinguishable photons (reference zero-delay fraction one half): the particle answer
        answer = quantum.pulse_train_interference(inputs(0.0, 1.0, 1.0, 0.0, 1.0, 1.0, 0.5, 0.75), None)
        self.assertAlmostEqual(answer["zero_delay_fraction"], 0.5)
        # more pairs in the light raise the zero-delay fraction by (1 - 2u) times the increase
        more = quantum.pulse_train_interference(inputs(0.1, 1.0, 1.0, 0.0, 1.0, 1.0, 0.03, 0.75), None)
        self.assertAlmostEqual(more["zero_delay_fraction"], 0.03 + 0.5 * 0.1)

    def test_wave_bound(self):
        wave = module(ROOT / "theories" / "classical-wave-light" / "modules" / "coincidences.py", "zr_wave")
        answer = wave.pulse_train_interference(inputs(0.02, 1.0, 1.0, 0.02, 1.0, 1.0, 0.03, 0.78), None)
        self.assertGreaterEqual(answer["zero_delay_fraction"], 0.5)
        self.assertGreaterEqual(answer["one_period_fraction"], 1.0)


@unittest.skipUnless(RECORDS.exists(), "the owner's uploads are not present")
class Records(unittest.TestCase):
    def test_quantum_dot_histograms(self):
        spec = evalspec.load("quantum/hom-quantum-dot")
        case = spec.cases[0]
        self.assertEqual(case["inputs"]["pulse_period_ns"], 12.5)
        self.assertLess(case["inputs"]["hbt_zero_delay_fraction"], 0.03)            # no wave gives less than 1
        self.assertLess(float(np.ravel(case["targets"]["zero_delay_fraction"])[0]), 0.05)

    def test_innsbruck_against_the_experimenters_evaluation(self):
        """longdist35 with the window of the experimenters' own evaluation file (2 ns either side)."""
        context = evalspec.BuildContext(PACK / "bell-innsbruck-raw")
        build = module(PACK / "bell-innsbruck-raw" / "build.py", "zr_innsbruck")
        text = (RECORDS / "Innsbruck_Bell-test_Weihs-1998_7185335" / "Alice" / "longdist35_R.dat").read_bytes().decode("latin-1")
        window = float(re.search(r"Window \[ns\]:\s+([\d.]+)", text).group(1))
        shift = float(re.search(r"Shift \[ns\]:\s+([-\d.]+)", text).group(1))
        s, sigma = (float(x) for x in re.search(r"\nS:\s+([\d.]+)\s+([\d.]+)", text).groups())
        coincidences = int(re.search(r"Coincidences:\s+(\d+)", text).group(1))
        ours = build.analyse(context, "longdist35", window)
        self.assertAlmostEqual(ours["shift_ns"], shift, delta=0.1)
        self.assertAlmostEqual(ours["coincidences"] / coincidences, 1.0, delta=0.002)
        self.assertAlmostEqual(ours["s"], s, delta=0.005)
        self.assertAlmostEqual(ours["sigma"], sigma, delta=0.001)

    def test_typed_numbers(self):
        done = subprocess.run([sys.executable, str(ROOT / "data" / "zenodo-quantum" / "check_typed_numbers.py")], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)


if __name__ == "__main__":
    unittest.main()
