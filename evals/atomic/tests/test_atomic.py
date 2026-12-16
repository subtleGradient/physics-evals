"""Checks of the atomic pack: what the data are, how the harness treats circular answers, and
that the ladder of theories is ranked as the physics says.

    python3 -m unittest discover -s evals/atomic/tests
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))

from harness import evalspec, run  # noqa: E402
from harness import theory as theory_module  # noqa: E402


def manifest(constants, observables=("constants.alpha",)):
    return {"name": "fake", "version": "0", "constants": list(constants), "parameters": [], "directory": str(ROOT),
            "observables": {name: {"status": "derived"} for name in observables}}


class Answers:
    """Stands in for harness.theory.TheoryProcess: answers every question with one number."""
    sandboxed, requests, seconds = True, 0, 0.0

    def __init__(self, value):
        self.value = value

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def ask(self, observable, inputs, outputs, calibration=None):
        self.requests += 1
        return {"outputs": {name: [self.value] * spec["n"] for name, spec in outputs.items()}}


class Refuses(Answers):
    def __enter__(self):
        raise AssertionError("a circular theory must not be started")


class ForbiddenConstants(unittest.TestCase):
    """eval.yaml 'forbidden_constants': a theory that consumes the constant it is asked for is refused."""

    @classmethod
    def setUpClass(cls):
        cls.alpha = evalspec.load("atomic/fine-structure-constant")
        cls.target = cls.alpha.cases[0]["targets"]["alpha"]

    def test_consuming_alpha_is_circular_and_the_theory_is_never_asked(self):
        result, answers = run.run_cell(manifest(["c", "alpha"]), self.alpha, process_factory=lambda: Refuses(0.0))
        self.assertEqual(result["circular"], ["alpha"])
        self.assertIn("circular", result["flags"])
        # A constant the theory consumes is an input of the theory: the cell is out of scope, not an error.
        self.assertEqual(result["score"]["all"]["verdict"], "ABSTAIN")
        self.assertEqual(result["requests"], 0)
        self.assertIn("is an input of this theory", answers["alpha"]["abstain"])

    def test_every_disguise_of_alpha_is_refused(self):
        for name in ("epsilon_0", "mu_0", "R_inf", "a_0"):
            result, _ = run.run_cell(manifest(["h", "c", "e", "m_e", name]), self.alpha, process_factory=lambda: Refuses(0.0))
            self.assertEqual(result["circular"], [name], name)

    def test_the_disguises_really_are_alpha(self):
        from harness.constants import CONSTANTS
        import math
        value = {name: entry[0] for name, entry in CONSTANTS.items()}
        h, c, e, m_e = value["h"], value["c"], value["e"], value["m_e"]
        routes = {
            "epsilon_0": e ** 2 / (2 * value["epsilon_0"] * h * c),
            "mu_0": value["mu_0"] * e ** 2 * c / (2 * h),
            "R_inf": math.sqrt(2 * h * value["R_inf"] / (m_e * c)),
            "a_0": h / (2 * math.pi * value["a_0"] * m_e * c),
        }
        for name, alpha in routes.items():
            self.assertAlmostEqual(alpha / self.target, 1.0, delta=1e-9, msg=name)

    def test_a_theory_that_consumes_no_forbidden_constant_is_asked_and_scored(self):
        result, _ = run.run_cell(manifest(["h", "c", "e", "m_e"]), self.alpha, process_factory=lambda: Answers(1 / 137))
        self.assertNotIn("circular", result)
        score = result["score"]["all"]
        self.assertEqual(score["verdict"], "FAIL")
        self.assertTrue(0.3 < score["closeness"] < 0.45, score["closeness"])
        exact, _ = run.run_cell(manifest([]), self.alpha, process_factory=lambda: Answers(self.target))
        self.assertEqual(exact["score"]["all"]["verdict"], "PASS")

    def test_the_shared_theories_take_alpha_as_input_and_abstain(self):
        for name in ("status-quo", "asymmetric-tensor"):
            shared = theory_module.load_manifest(name)
            self.assertIn("alpha", shared["constants"], name)
            self.assertNotIn("constants.alpha", shared["observables"], name)     # neither claims to predict alpha
            result, _ = run.run_cell(shared, self.alpha)
            self.assertEqual(result["score"]["all"]["verdict"], "ABSTAIN", name)
            self.assertNotIn("circular", result["flags"], name)

    def test_a_theory_that_consumed_alpha_and_claimed_it_would_be_refused(self):
        claimed = dict(theory_module.load_manifest("asymmetric-tensor"))
        claimed["observables"] = dict(claimed["observables"], **{"constants.alpha": {"status": "postulated"}})
        # Declared in the same fragment as the constant it reads: refused, as before.
        claimed["_fragment_constants"] = dict(claimed.get("_fragment_constants", {}), **{"constants.alpha": ["alpha"]})
        result, _ = run.run_cell(claimed, self.alpha, process_factory=lambda: Refuses(0.0))
        self.assertIn("alpha", result["circular"])

    def test_a_constant_read_by_another_module_is_withheld_not_refused(self):
        # Third session: a theory that reads the measured constant in one module and is asked to predict it by
        # another is run with the constant withheld for this eval (harness/run.py), and the cell says so.
        claimed = dict(theory_module.load_manifest("asymmetric-tensor"))
        claimed["observables"] = dict(claimed["observables"], **{"constants.alpha": {"status": "postulated"}})
        claimed["_fragment_constants"] = dict(claimed.get("_fragment_constants", {}), **{"constants.alpha": []})
        result, _ = run.run_cell(claimed, self.alpha, process_factory=lambda: Answers(0.0), probes=False)
        self.assertFalse(result.get("circular"))
        self.assertEqual(result.get("withheld_constants"), ["alpha"])

    def test_mass_ratio_forbids_the_proton_mass(self):
        ratio = evalspec.load("atomic/proton-electron-mass-ratio")
        result, _ = run.run_cell(manifest(["m_e", "m_p"], ["constants.proton_electron_mass_ratio"]), ratio,
                                 process_factory=lambda: Refuses(0.0))
        self.assertEqual(result["circular"], ["m_p"])


class WhatTheDataAre(unittest.TestCase):
    """The evals say which targets are measurements; these tests pin that to the flags in the files."""

    def test_hydrogen_levels_are_the_unbracketed_fine_structure_levels(self):
        levels = evalspec.load("atomic/hydrogen-levels")
        self.assertEqual(len(levels.cases), 27)
        ids = {case["id"] for case in levels.cases}
        self.assertIn("H-2s1/2", ids)
        self.assertNotIn("H-5s1/2", ids)          # bracketed in ASD (interpolated)
        self.assertNotIn("H-5g9/2", ids)          # parenthesised in ASD (calculated)
        for case in levels.cases:
            self.assertEqual((case["inputs"]["ref_n"], case["inputs"]["ref_l"], case["inputs"]["ref_j"]), (1, 0, 0.5))

    def test_lamb_shift_of_n2_is_the_radio_frequency_interval(self):
        lamb = {case["id"]: case for case in evalspec.load("atomic/hydrogen-lamb-shift").cases}
        self.assertEqual(sorted(lamb), ["H-2s1/2-2p1/2", "H-3s1/2-3p1/2", "H-4s1/2-4p1/2"])
        n2 = lamb["H-2s1/2-2p1/2"]["meta"]
        self.assertAlmostEqual(n2["interval_mhz"], 1057.847, delta=0.001)
        self.assertAlmostEqual(n2["sigma_mhz"], 0.009, delta=0.001)

    def test_term_values_are_limit_minus_level_for_published_sources(self):
        cases = {case["id"]: case for case in evalspec.load("atomic/heliumlike-term-values").cases}
        self.assertEqual(len(cases), 130)
        lithium = cases["Li-II-1s2s-3S1"]["meta"]
        self.assertAlmostEqual(lithium["term_value_cm1"], 610078.5260 - 476034.11, delta=1e-6)
        self.assertEqual(lithium["unc_cm1"], 0.10)
        self.assertTrue(all(case["meta"]["reference"].startswith("L") for case in cases.values()))
        self.assertFalse(any(name.startswith("Li-II") and case["inputs"]["l"] >= 3 for name, case in cases.items()))

    def test_reference_calculations_are_kept_apart_from_measurements(self):
        measured = evalspec.load("atomic/helium-ionization")
        self.assertEqual([case["meta"]["flag"] for case in measured.cases], ["measured"])
        self.assertNotEqual(measured.spec.get("counts"), False)
        for name, expected in (("atomic/hydrogenlike-ionization", 6), ("atomic/heliumlike-ionization", 4)):
            evaluation = evalspec.load(name)
            self.assertEqual(len(evaluation.cases), expected)
            self.assertTrue(all(case["meta"]["flag"] == "calculated" for case in evaluation.cases))
            self.assertIs(evaluation.spec["counts"], False)
            self.assertIn("not measurements", evaluation.spec["title"])

    def test_nuclear_masses(self):
        shared = evalspec.BuildContext(ROOT / "evals" / "atomic" / "helium-ionization").pack_module()
        ctx = evalspec.BuildContext(ROOT / "evals" / "atomic" / "helium-ionization")
        carbon = shared.nucleus(ctx, 6)
        # 12 u minus six electrons plus their binding energy (1030 eV is 1.1e-6 u)
        self.assertAlmostEqual(carbon["mass_u"], 12 - 6 * 5.485799e-4 + 1.106e-6, delta=2e-9)
        self.assertEqual(shared.nucleus(ctx, 2)["isotope"], "4He")


class Ladder(unittest.TestCase):
    """bohr < dirac < status-quo on hydrogen; each fails where its physics stops."""

    @classmethod
    def setUpClass(cls):
        cls.scores = {}
        for theory in ("bohr", "dirac", "status-quo", "asymmetric-tensor"):
            for name in ("hydrogen-levels", "hydrogen-lamb-shift", "hydrogen-fine-structure", "helium-ionization",
                         "heliumlike-term-values"):
                result, _ = run.run_cell(theory_module.load_manifest(theory), evalspec.load(f"atomic/{name}"), probes=False)
                cls.scores[(theory, name)] = result["score"]["all"]

    def closeness(self, theory, name):
        return self.scores[(theory, name)]["closeness"]

    def test_levels_are_graded(self):
        self.assertLess(self.closeness("asymmetric-tensor", "hydrogen-levels"), self.closeness("bohr", "hydrogen-levels"))
        self.assertLess(self.closeness("bohr", "hydrogen-levels"), self.closeness("dirac", "hydrogen-levels"))
        self.assertLess(self.closeness("dirac", "hydrogen-levels") + 0.2, self.closeness("status-quo", "hydrogen-levels"))
        self.assertTrue(0.4 < self.closeness("bohr", "hydrogen-levels") < 0.5)
        for theory in ("bohr", "dirac", "status-quo"):
            self.assertEqual(self.scores[(theory, "hydrogen-levels")]["verdict"], "FAIL")
        self.assertEqual(self.scores[("status-quo", "hydrogen-levels")]["stated"]["verdict"], "PASS")

    def test_fine_structure_needs_dirac_and_the_lamb_shift_needs_qed(self):
        self.assertLess(self.closeness("bohr", "hydrogen-fine-structure"), 0)
        self.assertGreater(self.closeness("dirac", "hydrogen-fine-structure"), 0.7)
        self.assertEqual(self.scores[("dirac", "hydrogen-fine-structure")]["verdict"], "FAIL")
        self.assertEqual(self.scores[("status-quo", "hydrogen-fine-structure")]["verdict"], "PASS")
        self.assertLess(self.closeness("dirac", "hydrogen-lamb-shift"), 0)
        self.assertGreater(self.closeness("status-quo", "hydrogen-lamb-shift"), 0.8)

    def test_helium(self):
        self.assertEqual(self.scores[("dirac", "helium-ionization")]["verdict"], "ABSTAIN")
        self.assertLess(self.closeness("bohr", "helium-ionization"), self.closeness("asymmetric-tensor", "helium-ionization"))
        self.assertLess(self.closeness("asymmetric-tensor", "helium-ionization") + 0.3, self.closeness("status-quo", "helium-ionization"))
        self.assertEqual(self.scores[("status-quo", "helium-ionization")]["stated"]["verdict"], "PASS")


    def test_excited_two_electron_levels(self):
        screened, status_quo = self.scores[("bohr", "heliumlike-term-values")], self.scores[("status-quo", "heliumlike-term-values")]
        self.assertEqual((screened["answered"], status_quo["answered"]), (130, 130))
        self.assertLess(screened["closeness"] + 0.1, status_quo["closeness"])
        self.assertEqual(self.scores[("asymmetric-tensor", "heliumlike-term-values")]["verdict"], "ABSTAIN")

    def test_core_polarizabilities_are_computed_not_typed(self):
        sys.path.insert(0, str(ROOT / "theories" / "status-quo" / "modules"))
        import atomic_bethe
        import atomic_twoelectron
        dipole, quadrupole, nonadiabatic = atomic_twoelectron.core_polarizabilities(atomic_bethe)
        self.assertAlmostEqual(dipole, 9 / 2, delta=1e-8)            # the exact values for hydrogen
        self.assertAlmostEqual(quadrupole, 15, delta=1e-7)
        self.assertAlmostEqual(nonadiabatic, 43 / 8, delta=1e-8)


class BetheLogarithm(unittest.TestCase):
    """The status-quo theory computes its Bethe logarithms; the same sums must obey the oscillator sum rules."""

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(ROOT / "theories" / "status-quo" / "modules"))
        import atomic_bethe
        cls.bethe = atomic_bethe

    def test_lyman_oscillator_strengths_sum_to_one(self):
        self.assertAlmostEqual(self.bethe._lyman_sum(lambda w: 1.0 + 0 * w), 1.0, delta=1e-9)

    def test_momentum_sum_rule_in_the_pseudo_spectrum(self):
        import numpy as np
        box = self.bethe._Box(50 + 8 * 16)
        for n, l, expected in ((1, 0, 1.0), (2, 0, 1.0), (2, 1, 0.0), (4, 2, 0.0)):
            u, du = self.bethe._radial(n, l, box.r)
            total = 0.0
            for l_mid, weight, source in ((l + 1, (l + 1) / (2 * l + 1), du - (l + 1) * u / box.r),
                                          (l - 1, l / (2 * l + 1), du + l * u / box.r)):
                if l_mid < 0:
                    continue
                energies, vectors = box.spectrum(l_mid)
                amplitude = vectors.T @ (box.basis @ (box.w * source))
                total += weight * float(np.sum(amplitude ** 2 * (energies + 1 / (2 * n * n))))
            self.assertAlmostEqual(total * n ** 3 / 2, expected, delta=1e-7, msg=f"n={n} l={l}")

    def test_values_are_stable_and_ordered(self):
        ground = self.bethe.bethe_logarithm(1, 0)
        self.assertTrue(2.98 < ground < 2.99)
        self.assertTrue(self.bethe.bethe_logarithm(2, 0) < ground)
        self.assertTrue(-0.05 < self.bethe.bethe_logarithm(2, 1) < 0)
        # the same level through two different boxes
        small, large = self.bethe._Box(50 + 8 * 16), self.bethe._Box(50 + 8 * 64)
        self.assertAlmostEqual(small.log_sum(3, 1), large.log_sum(3, 1), delta=1e-8)


if __name__ == "__main__":
    unittest.main()
