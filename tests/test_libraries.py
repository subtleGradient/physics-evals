"""Off-the-shelf libraries: only a row that declares one can import it, and it pays for all of it.

Run:  python3 -m unittest tests.test_libraries
"""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from harness import metadata, paths  # noqa: E402
from harness import theory as theory_module  # noqa: E402
from harness.theory import TheoryError, TheoryProcess  # noqa: E402

PROBE = r'''
import json, sys
for line in sys.stdin:
    request = json.loads(line)
    if request["type"] == "hello":
        print(json.dumps({"type": "ready"}), flush=True)
    elif request["type"] == "predict":
        seen = {}
        for label, statement in request["inputs"]["statements"].items():
            try:
                exec(statement, {})
                seen[label] = 1.0
            except Exception:
                seen[label] = 0.0
        print(json.dumps({"id": request["id"], "outputs": seen}), flush=True)
    else:
        break
'''

STATEMENTS = {
    "scipy_constants": "from scipy.constants import physical_constants, alpha",
    "sympy_physics": "from sympy.physics.hydrogen import E_nl",
    "toy": "import pe_toy_library; assert pe_toy_library.ANSWER == 42",
    "erfa": "import erfa; erfa.SRS; erfa.plan94",
    "astropy": "import astropy.cosmology",
    "numerics": "import numpy, scipy.integrate, mpmath",
}


def installed(name):
    try:
        theory_module.library_directories(name)
        return True
    except TheoryError:
        return False


class Libraries(unittest.TestCase):
    def setUp(self):
        if paths.landrun_binary() is None:
            self.skipTest("landrun not available")
        # A private libraries root with one toy library, so that the test does not depend on what is installed.
        self.root = tempfile.TemporaryDirectory(dir=paths.ROOT)
        toy = Path(self.root.name) / "pe_toy" / "pe_toy_library"
        toy.mkdir(parents=True)
        (toy / "__init__.py").write_text('"""A docstring that is not charged."""\nANSWER = 42\nTABLE = [1.2345678, 2.3456789]\n')
        (toy / "table.bin").write_bytes(bytes(range(256)) * 8)
        self.previous = theory_module.os.environ.get("PE_LIBRARIES")
        theory_module.os.environ["PE_LIBRARIES"] = self.root.name

    def tearDown(self):
        if getattr(self, "previous", None) is None:
            theory_module.os.environ.pop("PE_LIBRARIES", None)
        else:
            theory_module.os.environ["PE_LIBRARIES"] = self.previous
        if hasattr(self, "root"):
            self.root.cleanup()

    def ask(self, libraries, kind="engineering"):
        with tempfile.TemporaryDirectory(dir=paths.ROOT) as directory:
            (Path(directory) / "main.py").write_text(PROBE)
            manifest = {"name": "probe", "version": "0", "kind": kind, "command": ["python3", "main.py"], "constants": [],
                        "parameters": [], "observables": {}, "directory": directory, "libraries": libraries}
            with TheoryProcess(manifest, sandbox=True) as process:
                self.assertTrue(process.sandboxed)
                return process.ask("test.probe", {"statements": STATEMENTS}, {})["outputs"]

    def test_an_ordinary_theory_cannot_import_a_hidden_library(self):
        seen = self.ask([])
        self.assertEqual({key for key in ("scipy_constants", "sympy_physics", "toy", "erfa", "astropy") if seen[key]}, set(), "a library leaked")
        self.assertEqual(seen["numerics"], 1.0)

    def test_a_row_gets_the_libraries_it_declares_and_no_others(self):
        seen = self.ask(["pe_toy"])
        self.assertEqual(seen["toy"], 1.0, "the declared library must be importable")
        self.assertEqual({key for key in ("scipy_constants", "sympy_physics") if seen[key]}, set(), "an undeclared library leaked")
        if theory_module.mask_command() and installed("scipy.constants"):
            seen = self.ask(["scipy.constants"])
            self.assertEqual(seen["scipy_constants"], 1.0, "the declared part of the runtime must be unmasked")
            self.assertEqual({key for key in ("sympy_physics", "toy") if seen[key]}, set(), "an undeclared library leaked")

    def test_an_installed_library_brings_its_own_copy_of_a_masked_dependency(self):
        # astropy needs pyerfa, which is masked in the runtime: the copy installed with astropy is the one it gets.
        theory_module.os.environ.pop("PE_LIBRARIES", None) if self.previous is None else theory_module.os.environ.__setitem__("PE_LIBRARIES", self.previous)
        if not installed("astropy"):
            self.skipTest("astropy is not installed under the libraries root")
        seen = self.ask(["astropy"])
        self.assertEqual((seen["astropy"], seen["erfa"]), (1.0, 1.0))
        self.assertEqual({key for key in ("scipy_constants", "sympy_physics", "toy") if seen[key]}, set(), "an undeclared library leaked")

    def test_a_library_is_charged_whole(self):
        charge = metadata.library_charge("pe_toy")
        self.assertEqual((charge["files"], charge["python_files"]), (2, 1))
        self.assertGreater(charge["other_bits"], 8 * 256 * 0.5, "the binary table must be charged")
        self.assertGreater(charge["literal_bits"], 2 * 8 * 3.3 - 1, "the literals of the library are knobs")
        with tempfile.TemporaryDirectory(dir=paths.ROOT) as directory:
            (Path(directory) / "main.py").write_text(PROBE)
            manifest = {"name": "probe", "version": "0", "kind": "engineering", "command": ["python3", "main.py"], "constants": [],
                        "parameters": [], "observables": {}, "directory": directory, "charges": []}
            bare = metadata.analyse(dict(manifest, libraries=[]))
            full = metadata.analyse(dict(manifest, libraries=["pe_toy"]))
        self.assertAlmostEqual(full["description_bits"] - bare["description_bits"], charge["bits"])
        self.assertAlmostEqual(full["knob_bits"] - bare["knob_bits"], charge["knob_bits"])
        self.assertEqual(full["library_bits"], charge["bits"])

    def test_a_library_that_is_not_installed_is_an_error_of_the_row(self):
        with self.assertRaises(TheoryError):
            self.ask(["no_such_library"])
        with self.assertRaises(TheoryError):
            theory_module.library_directories("../data")

    def test_only_engineering_rows_may_declare_libraries(self):
        with tempfile.TemporaryDirectory(dir=paths.THEORIES, prefix="_tmp_") as directory:
            name = Path(directory).name
            for kind, fails in (("alternative", True), ("engineering", False)):
                (Path(directory) / "theory.yaml").write_text(
                    f"name: {name}\nversion: '0'\nkind: {kind}\nsummary: test\ncommand: [python3, main.py]\nlibraries: [pe_toy]\n")
                if fails:
                    with self.assertRaises(TheoryError):
                        theory_module.load_manifest(name)
                else:
                    self.assertEqual(theory_module.load_manifest(name)["libraries"], ["pe_toy"])


if __name__ == "__main__":
    unittest.main()
