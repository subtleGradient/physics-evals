"""Second round of the arms race against hard-coded answers (turn 5): the continuity walk, the order probe and
exact matches with the measured values.  Foreknowledge is free; what is tested is how an implementation behaves
on questions nobody measured, in an order nobody scored, and how close it lands to numbers that carry noise."""
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tests.test_probes import FakeProcess, MANIFEST, make_eval  # noqa: E402
from harness.run import run_cell  # noqa: E402

# Measurements of y = 2 x with noise of about one error bar: an honest formula misses each by about its sigma.
NOISE = [0.07, -0.12, 0.03, 0.11, -0.05, -0.09, 0.02, 0.13]
CASES = [{"id": f"c{index}", "inputs": {"x": 1.0 + 0.37 * index}, "targets": {"y": [2.0 * (1.0 + 0.37 * index) + NOISE[index]]},
          "sigma": {"y": [0.1]}} for index in range(8)]
JITTER = {"probes": {"jitter": {"inputs": ["x"], "rel": 1e-3}}}


def run(evaluation, function=None, factory=None):
    result, _ = run_cell(MANIFEST, evaluation, process_factory=factory or (lambda: FakeProcess(function)))
    return result


def cases():
    return [{key: (dict(value) if isinstance(value, dict) else value) for key, value in case.items()} for case in CASES]


class Continuity(unittest.TestCase):
    def test_a_formula_is_continuous(self):
        result = run(make_eval(cases(), JITTER), lambda inputs, outputs, calibration: {"y": [2.0 * inputs["x"]]})
        self.assertNotIn("discontinuous", result["flags"])
        self.assertGreater(result["probes"]["continuity"]["pairs"], 0)
        self.assertEqual(result["probes"]["continuity"]["discontinuous"], 0)

    def test_a_steep_but_smooth_formula_is_continuous(self):
        # A sharp resonance between two measured points: the change over a step is large, but it shrinks with the step.
        def resonance(inputs, outputs, calibration):
            x = inputs["x"]
            return {"y": [2.0 * x + 50.0 / (1.0 + ((x - 1.27) / 0.004) ** 2)]}
        result = run(make_eval(cases(), JITTER), resonance)
        self.assertNotIn("discontinuous", result["flags"])

    def test_a_nearest_neighbour_table_with_a_smooth_local_response_is_caught(self):
        # Defeats the jitter probe (the response to a 0.1 % step is proportional and smooth); the walk finds the seam.
        table = {case["inputs"]["x"]: case["targets"]["y"][0] for case in CASES}

        def smooth_table(inputs, outputs, calibration):
            x = inputs["x"]
            nearest = min(table, key=lambda key: abs(math.log(x / key)))
            return {"y": [table[nearest] * (x / nearest)]}
        result = run(make_eval(cases(), JITTER), smooth_table)
        self.assertEqual(result["score"]["all"]["verdict"], "PASS")
        self.assertNotIn("lookup-like", result["flags"])
        self.assertIn("discontinuous", result["flags"])

    def test_integer_inputs_are_not_walked(self):
        integer_cases = [{"id": f"c{n}", "inputs": {"n": n}, "targets": {"y": [1.0 / n ** 2 + 0.003]}, "sigma": {"y": [0.01]}}
                         for n in range(1, 6)]
        result = run(make_eval(integer_cases), lambda inputs, outputs, calibration: {"y": [1.0 / inputs["n"] ** 2]})
        self.assertNotIn("continuity", result["probes"])


    def test_a_quantum_number_on_the_jitter_list_is_not_walked(self):
        # J = 0, 1, 2, 3 written as reals: the jitter probe may nudge J, but a formula need not be continuous from J = 1 to 2.
        levels = [{"id": f"J{j}-{k}", "inputs": {"j": float(j), "k": k}, "targets": {"y": [1.0 + 0.5 * j + 0.013 * k]},
                   "sigma": {"y": [0.01]}} for j in range(4) for k in range(2)]
        step = run(make_eval(levels, {"probes": {"jitter": {"inputs": ["j"], "rel": 1e-3}}}),
                   lambda inputs, outputs, calibration: {"y": [1.0 + 0.5 * round(inputs["j"]) + 0.01 * inputs["j"] + 0.013 * inputs["k"]]})
        self.assertNotIn("continuity", step["probes"])
        walked = run(make_eval(levels, {"probes": {"jitter": {"inputs": ["j"], "rel": 1e-3}, "continuity": {"inputs": ["j"]}}}),
                     lambda inputs, outputs, calibration: {"y": [1.0 + 0.5 * round(inputs["j"]) + 0.01 * inputs["j"] + 0.013 * inputs["k"]]})
        self.assertIn("discontinuous", walked["flags"])         # an eval that names J for the walk gets it walked


class Order(unittest.TestCase):
    def test_a_formula_does_not_care_about_the_order(self):
        result = run(make_eval(cases(), JITTER), lambda inputs, outputs, calibration: {"y": [2.0 * inputs["x"]]})
        self.assertEqual(result["probes"]["order"]["changed"], 0)
        self.assertNotIn("order-dependent", result["flags"])

    def test_answers_by_position_in_the_session_are_caught(self):
        stored = [case["targets"]["y"] for case in CASES]

        class Positional(FakeProcess):
            def __init__(self):
                self.seen = {}
                super().__init__(self.answer)

            def answer(self, inputs, outputs, calibration):
                key = inputs["x"]
                if key not in self.seen:
                    if len(self.seen) < len(stored):
                        self.seen[key] = stored[len(self.seen)]
                    else:                                   # a later question: the nearest remembered one, smoothly
                        nearest = min(self.seen, key=lambda other: abs(other - key))
                        return {"y": [self.seen[nearest][0] * key / nearest]}
                return {"y": self.seen[key]}
        result = run(make_eval(cases(), JITTER), factory=Positional)
        self.assertEqual(result["score"]["all"]["verdict"], "PASS")
        self.assertIn("order-dependent", result["flags"])


class ExactMatches(unittest.TestCase):
    def test_an_honest_prediction_misses_the_noise(self):
        result = run(make_eval(cases()), lambda inputs, outputs, calibration: {"y": [2.0 * inputs["x"]]})
        self.assertEqual(result["exact"]["exact"], 0)
        self.assertNotIn("matches-measurement", result["flags"])

    def test_a_copied_single_number_is_caught(self):
        single = [{"id": "only", "inputs": {}, "targets": {"y": [80.3692]}, "sigma": {"y": [0.0133]}}]
        result = run(make_eval(single), lambda inputs, outputs, calibration: {"y": [80.3692]})
        self.assertIn("matches-measurement", result["flags"])
        honest = run(make_eval(single), lambda inputs, outputs, calibration: {"y": [80.357]})
        self.assertNotIn("matches-measurement", honest["flags"])

    def test_a_stated_uncertainty_does_not_excuse_extra_digits(self):
        single = [{"id": "only", "inputs": {}, "targets": {"y": [80.3692]}, "sigma": {"y": [0.0133]}}]

        class Stating(FakeProcess):
            def ask(self, observable, inputs, outputs, calibration=None):
                return {"outputs": {"y": [80.3693]}, "sigma": {"y": [0.8]}}      # claims one per cent, lands on the digits
        result = run(make_eval(single), factory=lambda: Stating(None))
        self.assertIn("matches-measurement", result["flags"])

    def test_nulls_and_integers_are_not_counted(self):
        exact = [{"id": "null", "inputs": {"which": "null"}, "targets": {"y": [0.0]}, "sigma": {"y": [0.1]}},
                 {"id": "count", "inputs": {"which": "count"}, "targets": {"y": [3.0]}, "sigma": {"y": [0.01]}}]
        result = run(make_eval(exact), lambda inputs, outputs, calibration: {"y": [0.0 if inputs["which"] == "null" else 3.0]})
        self.assertEqual(result["exact"]["considered"], 0)
        self.assertNotIn("matches-measurement", result["flags"])


if __name__ == "__main__":
    unittest.main()
