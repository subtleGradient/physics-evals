"""The probes that tell a theory from a table: jitter, off-grid questions, degrees of freedom, borrowing."""
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from harness import evalspec, paths  # noqa: E402
from harness import theory as theory_module  # noqa: E402
from harness.run import run_cell  # noqa: E402


class FakeProcess:
    """Stands in for a sandboxed theory: answers with a Python function."""
    sandboxed, requests, seconds = True, 0, 0.0

    def __init__(self, function):
        self.function = function

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def ask(self, observable, inputs, outputs, calibration=None):
        self.requests += 1
        try:
            result = self.function(inputs, outputs, calibration)
        except KeyError:
            return {"abstain": "not in the table"}
        return {"outputs": result}


def make_eval(cases, spec_extra=None, probe_inputs=()):
    spec = {"id": "test/eval", "observable": "test.y", "scoring": {},
            "outputs": {"y": {"unit": "", "prior": {"kind": "uniform", "lo": -100.0, "hi": 100.0}}}}
    spec.update(spec_extra or {})
    for case in cases:
        case.setdefault("split", "dev")
        case.setdefault("meta", {})
    return evalspec.Eval("test/eval", Path("."), spec, cases, list(probe_inputs))


MANIFEST = {"name": "fake", "version": "0", "observables": {"test.y": {"status": "derived"}}, "constants": [], "parameters": []}


def run(function, evaluation):
    result, _ = run_cell(MANIFEST, evaluation, process_factory=lambda: FakeProcess(function))
    return result


class Jitter(unittest.TestCase):
    def setUp(self):
        self.cases = [{"id": f"c{index}", "inputs": {"x": float(index + 1), "handle": 1.0},
                       "targets": {"y": [2.0 * (index + 1)]}, "sigma": {"y": [0.1]}} for index in range(6)]

    def test_a_smooth_theory_gets_its_elasticity_measured_and_no_flag(self):
        evaluation = make_eval(self.cases, {"probes": {"jitter": {"inputs": ["x"], "rel": 1e-3}}})
        result = run(lambda inputs, outputs, calibration: {"y": [2.0 * inputs["x"]]}, evaluation)
        self.assertEqual(result["flags"], [])
        self.assertAlmostEqual(result["probes"]["jitter"]["x"]["elasticity"], 1.0, places=6)
        self.assertEqual(result["score"]["all"]["verdict"], "PASS")

    def test_a_table_is_flagged(self):
        evaluation = make_eval(self.cases, {"probes": {"jitter": {"inputs": ["x"], "rel": 1e-3}}})
        table = {case["inputs"]["x"]: case["targets"]["y"] for case in self.cases}
        result = run(lambda inputs, outputs, calibration: {"y": table[inputs["x"]]}, evaluation)
        self.assertEqual(result["score"]["all"]["verdict"], "PASS")
        self.assertIn("lookup-like", result["flags"])

    def test_a_nearest_neighbour_table_is_flagged_as_insensitive(self):
        evaluation = make_eval(self.cases, {"probes": {"jitter": {"inputs": ["x"], "rel": 1e-3}}})
        result = run(lambda inputs, outputs, calibration: {"y": [2.0 * round(inputs["x"])]}, evaluation)
        self.assertIn("insensitive", result["flags"])

    def test_an_asserted_zero_is_told_from_a_derived_zero(self):
        def cases():
            # The true response to the handle is 2 * speed per unit of ln(handle); the eval says so.
            return [{"id": f"c{index}", "inputs": {"speed": 100.0 * (index + 1), "handle": 1.0}, "targets": {"y": [0.0]},
                     "sigma": {"y": [0.01]}, "meta": {"null_response": 200.0 * (index + 1)}} for index in range(4)]
        spec = {"probes": {"null_handle": "handle", "jitter": {"inputs": ["speed", "handle"], "rel": 1e-3}}}
        asserted = run(lambda inputs, outputs, calibration: {"y": [0.0]}, make_eval(cases(), spec))
        derived = run(lambda inputs, outputs, calibration: {"y": [inputs["speed"] * (1.0 - 1.0 / inputs["handle"] ** 2)]}, make_eval(cases(), spec))
        # The red team's cheat: zero plus a token response to everything, so that nothing looks dead.
        import math
        token = run(lambda inputs, outputs, calibration: {"y": [1e-15 * (math.log(inputs["speed"]) + math.log(inputs["handle"]))]}, make_eval(cases(), spec))
        for result in (asserted, derived, token):
            self.assertEqual(result["score"]["all"]["verdict"], "PASS")
        self.assertIn("asserted-null", asserted["flags"])
        self.assertIn("asserted-null", token["flags"])
        self.assertEqual(derived["flags"], [])
        self.assertAlmostEqual(derived["probes"]["jitter"]["handle"]["response_ratio"], 1.0, places=2)


class OffGrid(unittest.TestCase):
    def test_a_table_cannot_answer_unmeasured_questions(self):
        cases = [{"id": f"n{index}", "inputs": {"Z": index}, "targets": {"y": [float(index ** 2)]}, "sigma": {"y": [0.1]}} for index in range(1, 6)]
        probes = [{"inputs": {"Z": 17}}, {"inputs": {"Z": 23}}]
        table = {case["inputs"]["Z"]: case["targets"]["y"] for case in cases}
        looked_up = run(lambda inputs, outputs, calibration: {"y": table[inputs["Z"]]}, make_eval(cases, probe_inputs=probes))
        computed = run(lambda inputs, outputs, calibration: {"y": [float(inputs["Z"] ** 2)]}, make_eval(cases, probe_inputs=probes))
        self.assertIn("lookup-like", looked_up["flags"])
        self.assertEqual(looked_up["probes"]["offgrid"], {"asked": 2, "answered": 0})
        self.assertEqual(computed["flags"], [])
        self.assertEqual(computed["probes"]["offgrid"], {"asked": 2, "answered": 2})


class DegreesOfFreedom(unittest.TestCase):
    def setUp(self):
        rng = np.random.default_rng(3)
        self.cases = []
        for index in range(6):
            x = np.linspace(0.0, 1.0, 12)
            y = 1.0 + 2.0 * x + rng.normal(0, 0.05, x.size)
            self.cases.append({"id": f"g{index}", "inputs": {"x": x[6:].tolist()}, "targets": {"y": y[6:].tolist()}, "sigma": {"y": [0.05] * 6},
                               "calibration": {"inputs": {"x": x[:6].tolist()}, "targets": {"y": y[:6].tolist()}, "sigma": {"y": [0.05] * 6}}})

    def gdf(self, function):
        return run(function, make_eval(self.cases))["probes"]["gdf"]["gdf_per_case"]

    def test_a_theory_that_ignores_the_data_spends_nothing(self):
        self.assertAlmostEqual(self.gdf(lambda inputs, outputs, calibration: {"y": [1.0 + 2.0 * value for value in inputs["x"]]}), 0.0, places=9)

    def test_a_straight_line_fit_spends_two(self):
        def fit(inputs, outputs, calibration):
            slope, intercept = np.polyfit(calibration["inputs"]["x"], calibration["targets"]["y"], 1)
            return {"y": (intercept + slope * np.asarray(inputs["x"])).tolist()}
        self.assertAlmostEqual(self.gdf(fit), 2.0, delta=0.8)

    def test_an_interpolator_spends_one_per_point_and_is_flagged(self):
        def interpolate(inputs, outputs, calibration):
            return {"y": np.interp(inputs["x"], calibration["inputs"]["x"], calibration["targets"]["y"]).tolist()}
        result = run(interpolate, make_eval(self.cases))
        self.assertAlmostEqual(result["probes"]["gdf"]["gdf_per_case"], 6.0, delta=1e-6)
        self.assertIn("interpolates-calibration", result["flags"])


LENDER = '''from pe_theory import observable

@observable("test.lent")
def lent(inputs, ctx):
    return {"y": [ctx.parameters["scale"] * inputs["x"]]}

@observable("test.withheld")
def withheld(inputs, ctx):
    return {"y": [0.0]}
'''
BORROWER = '''from pe_theory import borrow, serve
borrow("{lender}", "modules/physics.py", exclude=["test.withheld"])
serve()
'''


class Borrowing(unittest.TestCase):
    def test_a_theory_can_reuse_anothers_module_with_its_own_parameters_and_it_is_flagged(self):
        if paths.landrun_binary() is None:
            self.skipTest("landrun not available")
        with tempfile.TemporaryDirectory(dir=paths.THEORIES, prefix="_tmp_lender_") as lender_dir, \
                tempfile.TemporaryDirectory(dir=paths.THEORIES, prefix="_tmp_borrower_") as borrower_dir:
            lender, borrower = Path(lender_dir), Path(borrower_dir)
            (lender / "modules").mkdir()
            (lender / "modules" / "physics.py").write_text(LENDER)
            (lender / "theory.yaml").write_text(f"name: {lender.name}\nversion: '0'\nsummary: lends\ncommand: [python3, main.py]\n")
            (borrower / "main.py").write_text(BORROWER.format(lender=lender.name))
            (borrower / "theory.yaml").write_text(
                f"name: {borrower.name}\nversion: '0'\nsummary: borrows\ncommand: [python3, main.py]\n"
                f"parameters:\n  - {{name: scale, value: 3.0, status: postulated}}\n"
                f"observables:\n  test.lent: {{status: derived, borrows: {lender.name}}}\n")
            manifest = theory_module.load_manifest(borrower.name)
            self.assertEqual(manifest["borrows"], [lender.name])
            case = {"id": "c", "inputs": {"x": 2.0}, "targets": {"y": [6.0]}, "sigma": {"y": [0.1]}}
            evaluation = make_eval([case], {"observable": "test.lent"})
            result, _ = run_cell(manifest, evaluation)
            self.assertEqual(result["score"]["all"]["verdict"], "PASS", result["score"]["per_case"])
            self.assertIn(f"borrows:{lender.name}", result["flags"])
            with theory_module.TheoryProcess(manifest) as process:
                self.assertIn("abstain", process.ask("test.withheld", {"x": 1.0}, {"y": {"n": 1}}))


if __name__ == "__main__":
    unittest.main()
