"""Checks of the two evals on the muonic Lamb shift: what the data are and how the error is put together.

    python3 -m unittest evals.atomic.tests.test_muonic   (or: discover -s evals/atomic/tests)
"""
import importlib.util
import math
import sys
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from harness import evalspec  # noqa: E402


def built(eval_name):
    directory = ROOT / "evals" / "atomic" / eval_name
    spec = importlib.util.spec_from_file_location("build_" + eval_name.replace("-", "_"), directory / "build.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.build(evalspec.BuildContext(directory))


TYPED = yaml.safe_load((ROOT / "data" / "muonic-atoms-typed" / "lamb_shifts_and_radii.yaml").read_text(encoding="utf-8"))


class Counted(unittest.TestCase):
    def test_one_case_with_the_printed_target(self):
        (case,) = built("muonic-hydrogen-lamb-shift")["cases"]
        self.assertEqual(case["targets"]["lamb_shift_milli_ev"], 202.3706)
        self.assertEqual(case["inputs"]["nuclear_charge_radius_fm"], 0.8529)

    def test_the_input_radius_is_not_one_that_contains_muonic_data(self):
        (case,) = built("muonic-hydrogen-lamb-shift")["cases"]
        # the CODATA 2022 recommended radius (0.84075 fm) is dominated by this very measurement
        recommended_fm = 0.84075   # printed in the same row of Table XVI, column 'Complete' (quoted in the data file)
        self.assertGreater(abs(case["inputs"]["nuclear_charge_radius_fm"] - recommended_fm), 0.01)
        self.assertIn("0.840 75(64)", TYPED["electron_side_radii"]["proton_codata2022_electronic_spectroscopy"]["where"])

    def test_sigma_is_measurement_and_propagated_input_radius(self):
        (case,) = built("muonic-hydrogen-lamb-shift")["cases"]
        from_radius = 2 * 5.2259 * 0.8529 * 0.0043
        self.assertAlmostEqual(case["sigma"]["lamb_shift_milli_ev"], math.hypot(0.0023, from_radius), places=12)
        self.assertAlmostEqual(case["meta"]["sigma_from_input_radius_milli_ev"], from_radius, places=12)
        self.assertGreater(from_radius, 10 * 0.0023)   # the input, not the measurement, sets the error

    def test_masses_are_the_codata_values(self):
        (case,) = built("muonic-hydrogen-lamb-shift")["cases"]
        self.assertAlmostEqual(case["inputs"]["nuclear_mass_u"], 1.0072764665789, places=12)
        self.assertAlmostEqual(case["inputs"]["lepton_mass_u"], 0.1134289257, places=12)

    def test_probe_questions_carry_no_target(self):
        probes = built("muonic-hydrogen-lamb-shift")["probe_inputs"]
        self.assertEqual(len(probes), 3)
        self.assertTrue(all("targets" not in probe for probe in probes))


class View(unittest.TestCase):
    def test_seven_cases_one_per_printed_radius(self):
        cases = built("muonic-lamb-shift-by-radius-source")["cases"]
        self.assertEqual(len(cases), len(TYPED["electron_side_radii"]))
        self.assertEqual(len({case["id"] for case in cases}), 7)
        self.assertEqual(sum(case["targets"]["lamb_shift_milli_ev"] == 202.3706 for case in cases), 6)
        deuterium = next(case for case in cases if case["id"].startswith("muD"))
        self.assertEqual(deuterium["targets"]["lamb_shift_milli_ev"], 202.8785)
        self.assertAlmostEqual(deuterium["inputs"]["nuclear_mass_u"], 2.013553212544, places=12)

    def test_printed_error_components_are_added_in_quadrature(self):
        cases = {case["id"]: case for case in built("muonic-lamb-shift-by-radius-source")["cases"]}
        self.assertAlmostEqual(cases["muH-from-mainz-2010-scattering"]["meta"]["radius_sigma_fm"], math.sqrt(0.005**2 + 0.004**2 + 0.002**2 + 0.004**2))
        self.assertAlmostEqual(cases["muH-from-prad-2019-scattering"]["meta"]["radius_sigma_fm"], math.hypot(0.007, 0.012))

    def test_the_view_is_not_counted_and_the_counted_eval_is(self):
        view = yaml.safe_load((ROOT / "evals/atomic/muonic-lamb-shift-by-radius-source/eval.yaml").read_text(encoding="utf-8"))
        counted = yaml.safe_load((ROOT / "evals/atomic/muonic-hydrogen-lamb-shift/eval.yaml").read_text(encoding="utf-8"))
        self.assertIs(view["counts"], False)
        self.assertTrue(counted.get("counts", True))
        for spec in (view, counted):
            self.assertEqual(spec["sectors"], ["quantum", "nuclear"])
            self.assertIn("year", spec)

    def test_every_typed_number_has_a_file_and_a_page(self):
        for block in ("lamb_shifts", "theory_coefficients", "electron_side_radii"):
            for name, entry in TYPED[block].items():
                self.assertIn("file", entry, name)
                self.assertIsInstance(entry["page"], int, name)
                self.assertTrue(entry["where"], name)


if __name__ == "__main__":
    unittest.main()
