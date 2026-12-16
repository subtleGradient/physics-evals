"""Checks of the status quo's white-dwarf module that need no data, and of the eval's build on synthetic stars.

    python3 -m unittest discover -s evals/cross/tests

The expectations are properties of the theory (closed forms and limits), not measurements.  The figure
5.83 / mu_e^2 solar masses for the limiting mass is the textbook value as the reviewer of this repository
recalled it; it is used as an expectation with a tolerance of half a per cent, and the module's own value
is also compared, tightly, with the closed form evaluated from the constants.
"""
import importlib.util
import math
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


checks = load(ROOT / "theories" / "status-quo" / "derivations" / "stars_checks.py", "stars_checks")
stars, constants = checks.stars, checks.constants
from harness import evalspec  # noqa: E402


class Limits(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.values = checks.checks(2.0)

    def test_limiting_mass_against_closed_form(self):
        v = self.values
        self.assertAlmostEqual(v["limiting_mass_module_msun"] / v["limiting_mass_closed_form_msun"], 1.0, delta=1e-5)

    def test_limiting_mass_against_textbook_figure(self):
        self.assertAlmostEqual(self.values["limiting_mass_times_mu_e_squared"], 5.83, delta=0.005 * 5.83)

    def test_limiting_mass_scales_as_inverse_square_of_mu_e(self):
        ratio = stars.limiting_mass_msun(1.0, constants) / stars.limiting_mass_msun(2.0, constants)
        self.assertAlmostEqual(ratio, 4.0, delta=1e-9)

    def test_radius_goes_to_zero_at_the_limit(self):
        v = self.values
        typical = stars.cold_radius_rsun(0.6, 2.0, constants)
        self.assertLess(v["radius_at_0.999_of_limit_rsun"], typical / 10)
        self.assertLess(v["radius_at_0.999999_of_limit_rsun"], v["radius_at_0.999_of_limit_rsun"] / 10)

    def test_no_answer_above_the_limit(self):
        self.assertIsNone(stars.cold_radius_rsun(1.01 * self.values["limiting_mass_module_msun"], 2.0, constants))

    def test_radius_decreases_with_mass(self):
        radii = [stars.cold_radius_rsun(mass, 2.0, constants) for mass in (0.2, 0.6, 1.0, 1.4)]
        self.assertEqual(radii, sorted(radii, reverse=True))

    def test_low_mass_slope_is_minus_one_third(self):
        self.assertAlmostEqual(self.values["low_mass_slope_dlnR_dlnM"], -1.0 / 3.0, delta=1e-4)

    def test_low_mass_coefficient_against_lane_emden(self):
        v = self.values
        self.assertAlmostEqual(v["low_mass_coefficient_module"] / v["low_mass_coefficient_closed_form"], 1.0, delta=1e-4)

    def test_lane_emden_integrator_against_the_exact_n_1_solution(self):
        xi1, w = checks.lane_emden(1.0)              # theta = sin(xi)/xi: xi_1 = pi, -xi^2 theta' = pi
        self.assertAlmostEqual(xi1, math.pi, delta=1e-8)
        self.assertAlmostEqual(w, math.pi, delta=1e-6)


class FakeContext:
    def __init__(self, path):
        self.path = path

    def data(self, relative):
        if self.path is None:
            raise evalspec.EvalError("absent")
        return self.path


class Build(unittest.TestCase):
    build = load(ROOT / "evals" / "cross" / "white-dwarf-mass-radius" / "build.py", "white_dwarf_build")

    def test_skipped_without_data(self):
        with self.assertRaises(evalspec.DataMissing):
            self.build.build(FakeContext(None))

    def test_not_counted_before_a_second_reader(self):
        """Today: no file, and the eval is not counted.  Later: it may be counted only if every star was re-read."""
        spec = yaml.safe_load((ROOT / "evals" / "cross" / "white-dwarf-mass-radius" / "eval.yaml").read_text(encoding="utf-8"))
        path = ROOT / "data" / "white-dwarfs" / "measured.yaml"
        if not path.exists():
            self.assertIs(spec.get("counts"), False)
            return
        for star in yaml.safe_load(path.read_text(encoding="utf-8"))["stars"]:
            self.assertTrue(star.get("typed_by"), star["name"])
            if spec.get("counts", True):
                self.assertTrue(star.get("reread_by"), f"{star['name']}: counted without a second reader")

    def test_template_holds_no_value(self):
        template = yaml.safe_load((ROOT / "data" / "white-dwarfs" / "TEMPLATE.yaml").read_text(encoding="utf-8"))
        for star in template["stars"]:
            filled = {key: value for key, value in star.items() if value is not None and key not in ("name", "nucleons_per_electron")}
            self.assertEqual(filled, {}, star["name"])

    def test_error_model_on_synthetic_stars(self):
        # Synthetic: three made-up stars ON the zero-temperature curve.  Not data; never written under data/.
        made_up = [{"name": f"synthetic {mass}", "mass_msun": mass, "mass_sigma_msun": 0.01 * mass,
                    "radius_rsun": stars.cold_radius_rsun(mass, 2.0, constants), "radius_sigma_rsun": 1e-4,
                    "effective_temperature_k": 1.0e4, "source": "synthetic", "where": "synthetic", "typed_by": "test"}
                   for mass in (0.5, 0.7, 0.9)]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "measured.yaml"
            path.write_text(yaml.safe_dump({"stars": made_up}), encoding="utf-8")
            cases = self.build.build(FakeContext(path))["cases"]
        self.assertEqual(len(cases), 3)
        slope = cases[0]["meta"]["slope_of_the_data"]
        self.assertTrue(-1.0 < slope < -0.5)                       # the curve between 0.5 and 0.9 solar masses
        for case, star in zip(cases, made_up):
            expected = math.hypot(1e-4, abs(slope) * star["radius_rsun"] * 0.01)
            self.assertAlmostEqual(case["sigma"]["radius_rsun"], expected, delta=1e-12)
            self.assertEqual(case["meta"]["reread_by"], "NOT RE-READ")


if __name__ == "__main__":
    unittest.main()
