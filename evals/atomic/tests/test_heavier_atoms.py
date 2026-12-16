"""Checks of the evals on sodium and mercury (third session): what the data are, and that the status quo's
calculations do what their text says.

    python3 -m unittest discover -s evals/atomic/tests
"""
import importlib.util
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))

from harness import constants, evalspec  # noqa: E402


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def cases(eval_name):
    directory = ROOT / "evals" / "atomic" / eval_name
    return load(directory / "build.py", "build_" + eval_name.replace("-", "_")).build(evalspec.BuildContext(directory))


class Context:
    constants = {name: constants.CONSTANTS[name][0] for name in ("alpha", "m_e", "m_u", "c", "e", "h")}
    parameters, outputs, calibration = {}, {}, None


class Data(unittest.TestCase):
    def test_franck_hertz_is_one_number_with_the_printed_accuracy(self):
        (case,) = cases("franck-hertz-1914")["cases"]
        self.assertEqual(case["targets"]["maxima_spacing_volt"], 4.9)
        self.assertEqual(case["sigma"]["maxima_spacing_volt"], 0.1)
        # the wavelength in the line table is an air wavelength: h c / (E_k - E_i) is 0.03 % longer
        h, c, e = (constants.CONSTANTS[name][0] for name in ("h", "c", "e"))
        vacuum_nm = h * c / (case["meta"]["upper_level_ev"] * e) * 1e9
        self.assertAlmostEqual(vacuum_nm / case["inputs"]["resonance_line_air_wavelength_nm"] - 1.0, 3.0e-4, delta=2e-5)

    def test_mercury_g_uses_every_tabulated_value_and_measured_energies_only(self):
        built = cases("mercury-lande-g")
        self.assertEqual(len(built["cases"]), 20)
        self.assertEqual(sum(case["inputs"]["coupling"] == "J1K" for case in built["cases"]), 3)
        for case in built["cases"]:
            digits = len(case["meta"]["g_text"].split(".")[1])
            self.assertAlmostEqual(case["sigma"]["g_factor"], 10.0 ** -digits)
        self.assertTrue(all("g_factor" not in probe.get("targets", {}) for probe in built["probe_inputs"]))

    def test_sodium_levels_are_the_unbracketed_rows(self):
        built = cases("sodium-term-values")
        self.assertEqual(len(built["cases"]), 46)
        ground = next(case for case in built["cases"] if case["id"] == "3s_1-2")
        self.assertAlmostEqual(ground["targets"]["term_value_ev"], 5.13907696)
        self.assertTrue(all(case["targets"]["term_value_ev"] > 0 for case in built["cases"]))
        # probes are bracketed rows: none of them is also a case
        scored = {(case["inputs"]["n"], case["inputs"]["l"], case["inputs"]["j"]) for case in built["cases"]}
        self.assertFalse(any((p["inputs"]["n"], p["inputs"]["l"], p["inputs"]["j"]) in scored for p in built["probe_inputs"]))

    def test_sodium_doublets_are_differences_of_the_same_rows(self):
        terms = {case["id"]: case for case in cases("sodium-term-values")["cases"]}
        doublets = cases("sodium-doublets")["cases"]
        self.assertEqual(len(doublets), 13)
        for case in doublets:
            n, letter = case["id"][:-1], case["id"][-1]
            l = "spdf".index(letter)
            upper = terms[f"{n}{letter}_{2 * l + 1}-2"]["targets"]["term_value_ev"]
            lower = terms[f"{n}{letter}_{2 * l - 1}-2"]["targets"]["term_value_ev"]
            self.assertAlmostEqual(case["targets"]["interval_ev"], lower - upper, places=12)
        self.assertTrue(all(case["targets"]["interval_ev"] > 0 for case in doublets if case["id"].endswith("p")))
        self.assertTrue(all(case["targets"]["interval_ev"] < 0 for case in doublets if case["id"].endswith("d")))


class StatusQuoZeeman(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module = load(ROOT / "theories" / "status-quo" / "modules" / "zeeman.py", "sq_zeeman")

    def test_pure_levels(self):
        lande = self.module.lande
        self.assertAlmostEqual(lande(0, 0.5, 0.5, 2.0), 2.0)          # 2S1/2
        self.assertAlmostEqual(lande(1, 0.5, 0.5, 2.0), 2.0 / 3.0)    # 2P1/2
        self.assertAlmostEqual(lande(1, 0.5, 1.5, 2.0), 4.0 / 3.0)    # 2P3/2
        self.assertAlmostEqual(lande(2, 0.0, 2.0, 2.0), 1.0)          # any singlet

    def test_mixing_conserves_the_sum_of_g(self):
        """The two J = l levels share their g: whatever the mixing, the sum is the sum of the pure values."""
        built = cases("mercury-lande-g")["cases"]
        pair = [case for case in built if case["id"] in ("5d10-6s-6p-3P-J-1", "5d10-6s-6p-1P-J-1")]
        total = sum(self.module.lande_g(case["inputs"], Context)[0]["g_factor"] for case in pair)
        g_s = self.module.spin_g(Context)
        self.assertAlmostEqual(total, self.module.lande(1, 1.0, 1.0, g_s) + 1.0, places=12)
        measured = sum(case["targets"]["g_factor"] for case in pair)
        self.assertAlmostEqual(measured, total, delta=1e-3)           # the measured sum agrees to 6e-4

    def test_projection_reduces_to_lande(self):
        """Coupling L to S by the two-step formula gives Lande's g."""
        g_s = self.module.spin_g(Context)
        self.assertAlmostEqual(self.module.projected(1.0, 2.0, g_s, 1.0, 3.0), self.module.lande(2, 1.0, 3.0, g_s), places=12)


class StatusQuoAlkali(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module = load(ROOT / "theories" / "status-quo" / "modules" / "atomic_alkali.py", "sq_alkali")
        cls.sodium = cls.module.atom(11.0, 10)

    def test_three_j(self):
        self.assertAlmostEqual(self.module.three_j_squared(0, 1, 1), 1.0 / 3.0)
        self.assertAlmostEqual(self.module.three_j_squared(1, 2, 1), 2.0 / 15.0)
        self.assertEqual(self.module.three_j_squared(1, 1, 1), 0.0)

    def test_hydrogen_without_a_core(self):
        """With no core electrons the machinery must give hydrogen: -1/(2 n^2), and zeta = alpha^2/2 <1/r^3>."""
        hydrogen = self.module.atom(1.0, 0)
        for n, l in ((1, 0), (2, 0), (2, 1), (3, 2), (5, 4)):
            self.assertAlmostEqual(hydrogen.level(n, l)[0], -0.5 / n ** 2, places=9)
        self.assertAlmostEqual(hydrogen.level(2, 1)[1], 1.0 / 24.0, places=9)        # <1/r^3> of 2p

    def test_core_is_self_consistent_and_normalized(self):
        grid, nodes = self.sodium.grid, self.sodium.inner_nodes
        for orbital in self.sodium.orbitals.values():
            self.assertAlmostEqual(float((grid.w[:nodes] * orbital ** 2).sum()), 1.0, places=10)
        self.assertAlmostEqual(float(self.sodium.core_charge_inside[-1]), 10.0, places=9)
        energies = self.sodium.core_energies
        self.assertTrue(energies[(1, 0)] < energies[(2, 0)] < energies[(2, 1)] < 0.0)

    def test_levels_approach_hydrogen_with_l(self):
        """Quantum defects fall with l; a 5g electron does not enter the core."""
        defect = lambda n, l: n - math.sqrt(-0.5 / self.sodium.level(n, l)[0])
        self.assertGreater(defect(3, 0), defect(3, 1))
        self.assertGreater(defect(3, 1), defect(3, 2))
        self.assertGreater(defect(4, 2), defect(4, 3))
        self.assertAlmostEqual(self.sodium.level(5, 4)[0], -0.02, places=8)


if __name__ == "__main__":
    unittest.main()
