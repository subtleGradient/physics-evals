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
sys.path.insert(0, str(ROOT / "sdk" / "python"))

from harness import constants, evalspec  # noqa: E402


def load_theory_module(path, name):
    """Import a theory module for a direct call; the SDK's registry holds one function per observable, so it is emptied first."""
    import pe_theory
    pe_theory._REGISTRY.pop("muonic_atom.lamb_shift", None)
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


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
        self.assertEqual(len(cases), len(TYPED["electron_side_radii"]) - 1)   # every radius but the helion's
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
        helium = yaml.safe_load((ROOT / "evals/atomic/muonic-helium3-lamb-shift/eval.yaml").read_text(encoding="utf-8"))
        self.assertIs(helium["counts"], False)   # ruling of the reviewer: a weak test whose three ingredients come from one paper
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



class Helium3(unittest.TestCase):
    def test_one_case_target_is_the_value_from_measured_transitions_alone(self):
        (case,) = built("muonic-helium3-lamb-shift")["cases"]
        self.assertEqual(case["targets"]["lamb_shift_milli_ev"], 1258.612)   # Eq. 11, not the 1258.598 of Eq. 14
        self.assertEqual(case["inputs"]["nuclear_charge"], 2)
        self.assertEqual(case["inputs"]["nuclear_charge_radius_fm"], 1.973)
        self.assertAlmostEqual(case["inputs"]["nuclear_mass_u"], 3.014932246932, places=12)

    def test_sigma_is_set_by_the_input_radius(self):
        (case,) = built("muonic-helium3-lamb-shift")["cases"]
        from_radius = 2 * 103.383 * 1.973 * 0.014
        self.assertAlmostEqual(case["sigma"]["lamb_shift_milli_ev"], math.hypot(0.086, from_radius), places=12)
        self.assertGreater(from_radius, 50 * 0.086)

    def test_the_hydrogen_cases_did_not_move_when_the_builder_was_shared(self):
        (case,) = built("muonic-hydrogen-lamb-shift")["cases"]
        self.assertEqual(case["inputs"], {"nuclear_charge": 1, "nuclear_mass_u": 1.0072764665789,
                                          "nuclear_charge_radius_fm": 0.8529, "lepton_mass_u": 0.1134289257})


class StatusQuoModule(unittest.TestCase):
    """The status quo's module: which part is its own calculation and which is the printed formula."""

    @classmethod
    def setUpClass(cls):
        path = ROOT / "theories" / "status-quo" / "modules" / "muonic_lamb_shift.py"
        cls.module = load_theory_module(path, "sq_muonic_lamb_shift")
        fragment = yaml.safe_load((ROOT / "theories/status-quo/observables.d/muonic_lamb_shift.yaml").read_text(encoding="utf-8"))

        class Context:
            constants = {name: constants.CONSTANTS[name][0] for name in fragment["constants"]}
            parameters = {entry["name"]: entry["value"] for entry in fragment["parameters"]}
            outputs, calibration = {}, None
        cls.ctx, cls.fragment = Context, fragment

    def answer(self, **changes):
        (case,) = built("muonic-hydrogen-lamb-shift")["cases"]
        function = self.module.lamb_shift
        function = getattr(function, "__wrapped__", function)
        return function(dict(case["inputs"], **changes), self.ctx)

    def test_own_vacuum_polarization_integral_reproduces_the_printed_leading_term(self):
        c = self.ctx.constants
        own = self.module.uehling_2p_minus_2s_milli_ev(1, c["m_mu"] / c["m_u"], c["m_p"] / c["m_u"], c)
        printed = TYPED["theory_coefficients"]["proton_review_2022"]["uehling_milli_ev"]   # 205.0074, review Eq. 38
        self.assertAlmostEqual(own, printed, delta=1e-4)

    def test_declared_parameters_are_the_typed_coefficients(self):
        p = self.ctx.parameters
        for short, nucleus in (("p", "proton"), ("d", "deuteron"), ("h", "helion")):
            typed = TYPED["theory_coefficients"][nucleus]
            for key in ("e_qed_milli_ev", "e_qed_error_milli_ev", "c_milli_ev_per_fm2", "e_ns_milli_ev", "e_ns_error_milli_ev"):
                self.assertEqual(p[f"muonic_{short}_{key}"], typed[key])

    def test_at_the_reference_masses_the_answer_is_the_printed_formula(self):
        outputs, extra = self.answer()
        printed = 206.0344 - 5.2259 * 0.8529 ** 2 + 0.0289
        self.assertAlmostEqual(outputs["lamb_shift_milli_ev"], printed, delta=2e-6)   # the eval's masses are the reference masses to 1e-9
        self.assertAlmostEqual(extra["sigma"]["lamb_shift_milli_ev"], math.hypot(0.0003, 0.0025))

    def test_it_responds_to_the_radius_and_to_the_lepton_mass(self):
        base = self.answer()[0]["lamb_shift_milli_ev"]
        self.assertAlmostEqual(self.answer(nuclear_charge_radius_fm=0.8529 * 1.01)[0]["lamb_shift_milli_ev"] - base,
                               -5.2259 * 0.8529 ** 2 * (1.01 ** 2 - 1), delta=1e-9)
        heavier = self.answer(lepton_mass_u=0.1134289257 * 1.01)[0]["lamb_shift_milli_ev"]
        self.assertGreater(heavier - base, 1.0)      # about 1.5 per cent of 205 meV minus the finite-size change
        self.assertLess(heavier - base, 4.0)

    def test_helium3_is_the_quoted_formula_and_other_nuclei_are_declined(self):
        (case,) = built("muonic-helium3-lamb-shift")["cases"]
        function = getattr(self.module.lamb_shift, "__wrapped__", self.module.lamb_shift)
        outputs, _ = function(case["inputs"], self.ctx)
        self.assertAlmostEqual(outputs["lamb_shift_milli_ev"], 1644.348 - 103.383 * 1.973 ** 2 + 15.499, delta=1e-5)
        with self.assertRaises(self.module.Abstain):
            function(dict(case["inputs"], nuclear_mass_u=4.001506179129), self.ctx)   # the alpha particle: no coefficients carried

    def test_the_observable_is_declared_a_lookup(self):
        self.assertEqual(self.fragment["observables"]["muonic_atom.lamb_shift"]["status"], "lookup")



class LeadingOrderRow(unittest.TestCase):
    """theories/muonic-leading-order: everything computed, nothing quoted."""

    def test_hydrogen_is_the_printed_uehling_term_plus_the_leading_finite_size_term(self):
        path = ROOT / "theories" / "muonic-leading-order" / "modules" / "lamb_shift.py"
        module = load_theory_module(path, "lo_lamb_shift")
        manifest = yaml.safe_load((ROOT / "theories/muonic-leading-order/theory.yaml").read_text(encoding="utf-8"))
        self.assertEqual(manifest["parameters"], [])
        self.assertEqual(manifest["observables"]["muonic_atom.lamb_shift"]["same_physics_as"], "status-quo")

        class Context:
            constants = {name: constants.CONSTANTS[name][0] for name in manifest["constants"]}
            parameters, outputs, calibration = {}, {}, None
        (case,) = built("muonic-hydrogen-lamb-shift")["cases"]
        function = getattr(module.lamb_shift, "__wrapped__", module.lamb_shift)
        answer = function(case["inputs"], Context)
        answer = answer[0] if isinstance(answer, tuple) else answer
        printed_uehling = TYPED["theory_coefficients"]["proton_review_2022"]["uehling_milli_ev"]
        reduced = module.reduced_mass_u(case["inputs"]["lepton_mass_u"], case["inputs"]["nuclear_mass_u"])
        size = module.finite_size_milli_ev(1, reduced, 1.0, Context.constants)
        self.assertAlmostEqual(size, -5.1975, delta=2e-4)          # leading coefficient; the full one is -5.2259 (CODATA 2022, Table XV)
        self.assertAlmostEqual(answer["lamb_shift_milli_ev"], printed_uehling + size * 0.8529 ** 2, delta=2e-4)


if __name__ == "__main__":
    unittest.main()
