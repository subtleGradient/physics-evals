"""Harness self-checks.  Run:  python3 -m unittest discover -s tests"""
import math
import sys
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from harness import constants, metadata, paths, scoring, theory  # noqa: E402
from harness.theory import TheoryProcess  # noqa: E402

UNIFORM = {"kind": "uniform", "lo": -10.0, "hi": 10.0}
LOG = {"kind": "loguniform", "lo": 1.0, "hi": 1000.0}


class Scoring(unittest.TestCase):
    def test_perfect_prediction_is_full_closeness(self):
        target = np.array([1.0, 2.0, 3.0])
        block = scoring.score_block(target, np.diag([0.01] * 3), target, UNIFORM)
        self.assertAlmostEqual(block["matched_bits"], block["available_bits"])
        self.assertEqual(block["chi2"], 0.0)

    def test_noise_has_zero_expected_gain(self):
        rng = np.random.default_rng(0)
        for prior in (UNIFORM, LOG):
            gains = []
            for _ in range(400):
                if prior["kind"] == "uniform":
                    target = rng.uniform(-8, 8, 50)
                    guess = rng.uniform(prior["lo"], prior["hi"], 50)
                    cov = np.diag(np.full(50, 0.05 ** 2))
                else:
                    target = 10 ** rng.uniform(0.3, 2.7, 50)
                    guess = 10 ** rng.uniform(0, 3, 50)
                    cov = np.diag((0.05 * target) ** 2)
                block = scoring.score_block(target, cov, guess, prior)
                gains.append(block["matched_bits"] / block["available_bits"])
            self.assertLess(abs(float(np.mean(gains))), 0.01, prior["kind"])

    def test_closeness_is_graded(self):
        target = np.array([100.0])
        cov = np.array([[1e-12]])
        previous = -1.0
        for relative in (0.5, 0.1, 0.01, 1e-3, 1e-5):
            block = scoring.score_block(target, cov, target * (1 + relative), LOG)
            closeness = block["matched_bits"] / block["available_bits"]
            self.assertGreater(closeness, previous)
            previous = closeness
        self.assertLess(previous, 1.0)

    def test_free_offset_is_profiled(self):
        target = np.linspace(1.0, 2.0, 20)
        cov = np.diag(np.full(20, 0.01))
        shifted = scoring.score_block(target, cov, target + 3.7, UNIFORM, free_offset=True)
        self.assertAlmostEqual(shifted["chi2"], 0.0, places=8)
        self.assertAlmostEqual(shifted["offset"], 3.7, places=8)
        self.assertEqual(shifted["nuisance"], 1)

    def test_correlated_fraction_absorbs_a_common_scale_error(self):
        target = np.full(30, 100.0)
        case = {"sigma": {"v": [1.0] * 30}, "corr_frac": {"v": 0.1}}
        cov = scoring.case_covariance(case, "v", target)
        scaled = scoring.score_block(target, cov, target * 1.1, UNIFORM | {"hi": 1000.0})
        plain = scoring.score_block(target, np.diag([1.0] * 30), target * 1.1, UNIFORM | {"hi": 1000.0})
        self.assertLess(scaled["chi2"], 2.0)
        self.assertGreater(plain["chi2"], 1000.0)

    def test_theory_sigma_is_scored_separately_and_its_vagueness_recorded(self):
        target = np.array([10.0])
        cov = np.array([[1e-6]])
        bare = scoring.score_block(target, cov, [10.1], UNIFORM | {"hi": 100.0})
        stated = scoring.score_block(target, cov, [10.1], UNIFORM | {"hi": 100.0}, theory_sigma=[0.1])
        self.assertGreater(bare["chi2"], 1000.0)
        self.assertGreater(stated["chi2"], 1000.0)          # the strict verdict ignores the stated uncertainty
        self.assertLess(stated["chi2_stated"], 1.5)
        self.assertEqual(bare["matched_bits"], stated["matched_bits"])
        self.assertGreater(stated["vague_bits"], 5.0)       # and what it costs is recorded

    def test_sigma_equivalent_matches_known_values_and_survives_underflow(self):
        p, sigma = scoring.sigma_equivalent(9.0, 1)
        self.assertAlmostEqual(sigma, 3.0, places=6)
        self.assertAlmostEqual(p, 0.0026998, places=6)
        _, huge = scoring.sigma_equivalent(1e7, 2000)
        self.assertTrue(math.isfinite(huge) and huge > 1000)

    def test_invalid_predictions_raise(self):
        for bad in ([1.0, 2.0], [float("nan")], "x", None):
            with self.assertRaises(ValueError):
                scoring.validate_prediction(bad, 1)


class Verdicts(unittest.TestCase):
    def test_median_case_rule_is_robust_to_one_bad_case(self):
        summary = {"answered": 3, "errors": 0, "dof": 30, "chi2_per_dof": 9.0, "median_case_chi2_per_n": 1.1, "p_value": 0.0, "sigma": 9.0}
        self.assertEqual(scoring.verdict_of(summary, {"chi2_per_dof_max": 2.0}), "FAIL")
        self.assertEqual(scoring.verdict_of(summary, {"chi2_per_dof_max": 2.0, "statistic": "median_case"}), "PASS")

    def test_default_rule_uses_the_p_value(self):
        base = {"answered": 1, "errors": 0, "dof": 1}
        self.assertEqual(scoring.verdict_of(base | {"p_value": 0.5, "sigma": 0.7}, {}), "PASS")
        self.assertEqual(scoring.verdict_of(base | {"p_value": 1e-4, "sigma": 3.9}, {}), "TENSION")
        self.assertEqual(scoring.verdict_of(base | {"p_value": 1e-9, "sigma": 6.1}, {}), "FAIL")
        self.assertEqual(scoring.verdict_of({"answered": 0, "errors": 0, "dof": 0}, {}), "ABSTAIN")


class Metadata(unittest.TestCase):
    def test_significant_digits(self):
        cases = {"1": 1, "2.0": 1, "0.5": 1, "10": 1, "1e-3": 1, "42.98": 4, "1.2e-10": 2, "0.007297": 4, "137": 3, "6.67430e-11": 5}
        for text, expected in cases.items():
            self.assertEqual(metadata.significant_digits(text), expected, text)

    def test_python_literals_ignore_comments(self):
        found = metadata.python_literals("x = 3.25  # 1.234567\ny = 'see 9.87654'\n")
        self.assertEqual(found, ["3.25"])

    def test_numbers_and_blobs_inside_strings_are_charged_and_prose_is_not(self):
        import base64
        import os
        blob = base64.b85encode(os.urandom(3000)).decode().replace('"', "x").replace("\\", "y")
        lines = ['def f():', '    """Docstring quoting 42.98 arcsec is free."""', '    a = float("7.2973525643e-3")',
                 '    raise ValueError("a plain sentence explaining why the theory abstains here")', 'TABLE = "' + blob + '"', '']
        language, numbers, blob_bits = metadata.file_literals(Path("x.py"), "\n".join(lines).encode())
        self.assertIn("7.2973525643e-3", numbers)
        self.assertNotIn("42.98", numbers)
        self.assertGreater(blob_bits, 8 * 2500)            # the table is charged at about its information content
        clean = "\n".join(lines[:2] + lines[3:4] + [""])
        self.assertEqual(metadata.file_literals(Path("y.py"), clean.encode())[1:], ([], 0.0))


class Constants(unittest.TestCase):
    def test_only_requested_constants_are_given(self):
        self.assertEqual(set(constants.select(["c", "G"])), {"c", "G"})
        with self.assertRaises(KeyError):
            constants.select(["speed_of_dark"])

    def test_values_agree_with_the_codata_file_when_present(self):
        path = paths.uploads_root() / "05_particle-physics-datasets/data/constants/codata_allascii.txt"
        if not path.exists():
            self.skipTest("CODATA file not present")
        names = {"alpha": "fine-structure constant", "m_e": "electron mass", "m_p": "proton mass", "m_n": "neutron mass",
                 "G": "Newtonian constant of gravitation", "R_inf": "Rydberg constant", "a_0": "Bohr radius",
                 "m_u": "atomic mass constant", "m_mu": "muon mass", "epsilon_0": "vacuum electric permittivity",
                 "mu_0": "vacuum mag. permeability", "MeV_per_u": "atomic mass constant energy equivalent in MeV"}
        text = path.read_text()
        for key, label in names.items():
            line = next((line for line in text.splitlines() if line.startswith(label + "  ")), None)
            self.assertIsNotNone(line, label)
            value = float(line[60:85].replace(" ", "").replace("...", ""))
            self.assertAlmostEqual(constants.CONSTANTS[key][0] / value, 1.0, places=9, msg=key)


SNOOP = r'''
import json, sys, os, socket
for line in sys.stdin:
    request = json.loads(line)
    if request["type"] == "hello":
        print(json.dumps({"type": "ready"}), flush=True)
    elif request["type"] == "predict":
        seen = {}
        for label, path in request["inputs"]["paths"].items():
            try:
                os.listdir(path) if os.path.isdir(path) else open(path).read(1)
                seen[label] = 1.0
            except OSError:
                seen[label] = 0.0
        try:
            socket.create_connection(("1.1.1.1", 53), timeout=1)
            seen["network"] = 1.0
        except OSError:
            seen["network"] = 0.0
        for label, statement in (("library_constants", "from scipy.constants import physical_constants, alpha"),
                                 ("library_cosmology", "import astropy.cosmology"),
                                 ("numerics", "import scipy.optimize, scipy.integrate, scipy.special, numpy, mpmath")):
            try:
                exec(statement, {})
                seen[label] = 1.0
            except Exception:
                seen[label] = 0.0
        constants_source = os.path.join(os.path.dirname(os.path.dirname(__import__("scipy").__file__)), "scipy", "constants", "_codata.py")
        seen["library_constants_file"] = 1.0 if os.path.exists(constants_source) else 0.0
        print(json.dumps({"id": request["id"], "outputs": seen}), flush=True)
    else:
        break
'''


class Sandbox(unittest.TestCase):
    def test_a_theory_reads_its_runtime_files_and_nothing_else(self):
        if theory.sandbox_backend() is None:
            self.skipTest("no sandbox on this machine")
        import tempfile
        with tempfile.TemporaryDirectory(dir=paths.ROOT) as directory:
            base = Path(directory)
            (base / "main.py").write_text(SNOOP)
            for relative in ("modules/physics.py", "derivations/table.csv", ".cache/table.bin", "theory.yaml", "tests/answers.json"):
                (base / relative).parent.mkdir(parents=True, exist_ok=True)
                (base / relative).write_text("1.2345")
            manifest = {"name": "snoop", "version": "0", "command": ["python3", "main.py"], "constants": [],
                        "parameters": [], "observables": {}, "directory": directory}
            # The theory runs from its stage (harness/staging.py): its files are there, under the same relative names,
            # and the copies in the repository, comments and all, are out of reach.
            allowed = {"own_main": "main.py", "own_module": "modules/physics.py"}
            denied = {"data": str(paths.DATA), "evals": str(paths.EVALS), "results": str(paths.RESULTS),
                      "other_theory": str(paths.THEORIES / "_oracle"), "home": str(Path.home()),
                      "uploads": str(paths.uploads_root()), "own_derivations": str(base / "derivations/table.csv"),
                      "own_hidden_cache": str(base / ".cache/table.bin"), "own_manifest": str(base / "theory.yaml"),
                      "own_tests": str(base / "tests/answers.json"), "other_processes": "/proc/1/environ",
                      "own_main_in_repository": str(base / "main.py"), "sdk_in_repository": str(paths.SDK / "python"),
                      "own_derivations_relative": "derivations/table.csv", "own_manifest_relative": "theory.yaml",
                      # documents of the system: on this machine TeX Live carries CODATA constants and a nuclear mass table
                      "system_documents": "/usr/share/doc", "texlive": "/usr/share/texlive", "texmf": "/usr/share/texmf",
                      "texlive_constants": "/usr/share/texlive/texmf-dist/scripts/lua-physical/physical-definition.lua",
                      "texlive_nuclear_masses": "/usr/share/texlive/texmf-dist/tex/latex/nucleardata/massdata.csv",
                      "opt": "/opt", "etc_whole": "/etc/hostname"}
            with TheoryProcess(manifest, sandbox=True) as process:
                self.assertTrue(process.sandboxed)
                answer = process.ask("test.snoop", {"paths": allowed | denied}, {})
            seen = answer["outputs"]
            self.assertEqual({key for key in allowed if not seen[key]}, set(), "the theory cannot read its own run-time files")
            self.assertEqual({key for key in list(denied) + ["network", "library_constants", "library_cosmology", "library_constants_file"] if seen[key]}, set(), "the sandbox leaked")
            self.assertEqual(seen["numerics"], 1.0, "the numerical libraries must stay importable")

    def test_whatever_a_theory_can_read_is_charged(self):
        import tempfile
        with tempfile.TemporaryDirectory(dir=paths.ROOT) as directory:
            base = Path(directory)
            (base / "main.py").write_text("x = 2")
            manifest = {"name": "t", "version": "0", "command": ["python3", "main.py"], "constants": [], "borrows": [],
                        "parameters": [], "observables": {}, "directory": directory}
            clean = metadata.analyse(manifest)["knob_bits"]
            self.assertEqual(clean, 0.0)
            (base / "table.bin").write_bytes(bytes(range(256)) * 8)                    # opaque run-time file
            opaque = metadata.analyse(manifest)
            self.assertGreater(opaque["opaque_bits"], 1000.0)
            (base / "table.bin").unlink()
            (base / "derivations").mkdir()
            (base / "derivations" / "notes.csv").write_text("3.14159,2.71828")       # not readable at run time: free
            self.assertEqual(metadata.analyse(manifest)["knob_bits"], 0.0)
            manifest["parameters"] = [{"name": "k", "value": 1.23456, "status": "measured"},
                                      {"name": "table", "value": "0.111 0.222 0.333", "status": "derived"}]
            charged = metadata.analyse(manifest)["parameter_bits"]
            self.assertGreater(charged, 6 * 3.3 + 3 * 3 * 3.3 - 1)                       # every declared number, whatever its status


if __name__ == "__main__":
    unittest.main()
