"""Checks of the Lorentz pack: reductions, and the ranking the pack exists to produce.

    python3 -m unittest discover -s evals/lorentz/tests

The ranking tests start the reference theories in the sandbox, as ./pe run does.
"""
import math
import subprocess
import sys
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from harness import evalspec, run  # noqa: E402
from harness import theory as theory_module  # noqa: E402

PACK = Path(__file__).resolve().parents[1]
CTX = evalspec.BuildContext(PACK / "light-speed-isotropy")
SHARED = CTX.pack_module()


def cell(theory, eval_name, probes=True):
    result, _ = run.run_cell(theory_module.load_manifest(theory), evalspec.load(f"lorentz/{eval_name}"), probes=probes)
    return result


class Reductions(unittest.TestCase):
    def test_published_numbers_are_reproduced(self):
        done = subprocess.run([sys.executable, str(PACK / "check_reductions.py")], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout[-2000:])

    def test_amplitude_model_against_table_iii(self):
        as_printed, mirrored = SHARED.check_table_iii()
        self.assertLess(mirrored, 1e-12)
        self.assertGreater(as_printed, 0.1)       # the printed table differs in the amplitudes odd in declination

    def test_preferred_frame_tensor_roundtrip(self):
        """A synthetic kappa_e- built from a known A is recovered by the projection."""
        direction = SHARED.unit(123.0, -7.0)
        tensor = np.outer(direction, direction) * 1.5e-6
        truth = 3.0e-12
        kappa = -2.0 * truth * SHARED.traceless(tensor)
        table = {name: [value, 1.0] for name, value in zip(SHARED.KAPPA_COMPONENTS, SHARED.tensor_components(kappa))}
        value, _, chi2 = SHARED.project_kappa(table, 1.0, tensor)
        self.assertAlmostEqual(value / truth, 1.0, places=9)
        self.assertLess(chi2, 1e-12)

    def test_electron_projection_roundtrip(self):
        velocity = SHARED.unit(40.0, 20.0) * 1.0e-3
        tensor = np.outer(velocity, velocity)
        truth = 2.0e-9                                  # e: kinetic anisotropy / (v/c)^2
        c = -(truth / 2.0) * tensor
        components = SHARED.tensor_components(c, SHARED.ELECTRON_COMPONENTS)
        rows = [{"coefficients": row, "value": float(np.dot(row, components)), "sigma": 1.0}
                for row in ([1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1])]
        value, _, _ = SHARED.project_electron(rows, tensor)
        self.assertAlmostEqual(value / truth, 1.0, places=9)

    def test_grb_intervals_contain_zero_or_say_so(self):
        for row in SHARED.grb_lags(CTX):
            for order in (1, 2):
                lower, upper = row[f"interval_{order}"]
                self.assertLess(lower, 0.0)
                self.assertGreater(upper, 0.0)


class Ranking(unittest.TestCase):
    def verdict(self, theory, eval_name):
        return cell(theory, eval_name, probes=False)["score"]["all"]["verdict"]

    def test_status_quo_passes_everything(self):
        for name in ("light-speed-isotropy", "time-dilation-ives-stilwell", "electron-isotropy", "vacuum-dispersion-grb",
                     "free-fall-universality", "gw-polarization"):
            self.assertEqual(self.verdict("status-quo", name), "PASS", name)

    def test_the_pair_of_ethers(self):
        for name in ("light-speed-isotropy", "time-dilation-ives-stilwell", "electron-isotropy"):
            self.assertEqual(self.verdict("ether-rigid", name), "FAIL", name)
            self.assertEqual(self.verdict("ether-lorentz", name), "PASS", name)
        self.assertEqual(self.verdict("ether-rigid", "vacuum-dispersion-grb"), "PASS")

    def test_each_remaining_eval_has_a_failing_theory(self):
        self.assertEqual(self.verdict("ether-lattice", "vacuum-dispersion-grb"), "FAIL")
        self.assertEqual(self.verdict("defect-count-gravity", "free-fall-universality"), "FAIL")
        self.assertEqual(self.verdict("asymmetric-tensor", "gw-polarization"), "FAIL")


class NullHandle(unittest.TestCase):
    def test_derived_nulls_respond_and_asserted_nulls_are_flagged(self):
        derived = cell("status-quo", "light-speed-isotropy")
        self.assertEqual(derived["probes"]["jitter"]["matter_to_light_speed_ratio"]["kind"], "smooth")
        self.assertEqual(derived["probes"]["jitter"]["lab_speed_kms"]["kind"], "dead")
        self.assertNotIn("asserted-null", derived["flags"])
        rigid = cell("ether-rigid", "light-speed-isotropy")
        self.assertAlmostEqual(rigid["probes"]["jitter"]["lab_speed_kms"]["elasticity"], 2.0, places=2)
        asserted = cell("newton", "free-fall-universality")
        self.assertIn("asserted-null", asserted["flags"])

    def test_handle_formula_limits(self):
        """q - q^2: zero at r = 1, the rigid-rod value as r grows, (b^2/2)(1 - 1/r^2) to leading order."""
        def answer(b2, ratio):
            small = b2 * (1.0 - 1.0 / ratio ** 2) / (1.0 - b2 / ratio ** 2)
            q = math.sqrt(1.0 - small)
            return q * small / (1.0 + q)
        b2 = 1.5e-6
        self.assertEqual(answer(b2, 1.0), 0.0)
        rigid = math.sqrt(1.0 - b2) - (1.0 - b2)
        self.assertAlmostEqual(answer(b2, 1.0e9) / rigid, 1.0, places=9)
        self.assertAlmostEqual(answer(b2, 1.001) / (0.5 * b2 * (1.0 - 1.0 / 1.001 ** 2)), 1.0, places=5)


if __name__ == "__main__":
    unittest.main()
