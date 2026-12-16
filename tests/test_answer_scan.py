"""The answer scan: a scored number written in a theory is found, a derived one is not."""
import tempfile
import unittest
from pathlib import Path

from harness import answer_scan


class AnswerScan(unittest.TestCase):
    def manifest(self, source, parameters=()):
        directory = Path(tempfile.mkdtemp())
        (directory / "main.py").write_text(source, encoding="utf-8")
        return {"name": "t", "directory": str(directory), "command": ["python3", "main.py"], "parameters": list(parameters),
                "constants": [], "observables": {}, "borrows": []}

    def test_typed_answer_is_found(self):
        found = answer_scan.matches(self.manifest("MASS = 125.25\n"), {"particle/higgs-mass": [125.25]})
        self.assertEqual([(match["eval"], match["prefix"]) for match in found], [("particle/higgs-mass", 0)])

    def test_rounded_answer_is_found_to_its_own_digits(self):
        found = answer_scan.matches(self.manifest("W = 80.37\n"), {"particle/w-mass": [80.3692]})
        self.assertEqual(len(found), 1)

    def test_unit_prefix_is_reported_as_such(self):
        found = answer_scan.matches(self.manifest("W_MEV = 80369.2\n"), {"particle/w-mass": [80.3692]})
        self.assertEqual([match["prefix"] for match in found], [-3])

    def test_parameter_value_is_found(self):
        manifest = self.manifest("x = 1\n", [{"name": "n_s", "value": 0.9649, "status": "fitted"}])
        self.assertEqual(len(answer_scan.matches(manifest, {"cosmology/planck2018-primordial": [0.9649]})), 1)

    def test_parameter_with_a_trailing_zero_is_found(self):
        manifest = self.manifest("x = 1" + chr(10), [{"name": "alpha_s", "value": 0.118, "status": "measured"}])
        self.assertEqual(len(answer_scan.matches(manifest, {"particle/gauge-coupling-unification": [0.1180]})), 1)
        self.assertEqual(answer_scan.matches(manifest, {"particle/gauge-coupling-unification": [0.1209]}), [])

    def test_a_derivation_is_not_a_match(self):
        source = "import math\nALPHA = 1 / 137.035999\nA_E = ALPHA / (2 * math.pi)\nSHORT = 80.4\n"
        self.assertEqual(answer_scan.matches(self.manifest(source), {"particle/electron-anomaly": [0.00115965218], "particle/w-mass": [80.3692]}), [])


if __name__ == "__main__":
    unittest.main()
