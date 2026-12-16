"""The stripped-source probe: a theory whose answers change without its comments was reading them."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from harness import evalspec, theory as theory_module  # noqa: E402
from harness.run import strip_python, run_cell  # noqa: E402


class StripPython(unittest.TestCase):
    def test_comments_and_docstrings_go_code_stays(self):
        source = '"""module doc"""\n# alpha = 0.0073\nX = 2  # two\n\ndef f(y):\n    """doc only"""\n\nclass C:\n    """doc"""\n    def g(self):\n        return X + 1\n'
        stripped = strip_python(source)
        self.assertNotIn("0.0073", stripped)
        self.assertNotIn("doc", stripped)
        self.assertIn("X = 2", stripped)
        self.assertIn("return X + 1", stripped)
        compile(stripped, "<stripped>", "exec")


class Fixture(unittest.TestCase):
    def test_comment_reader_is_flagged(self):
        manifest = theory_module.load_manifest("_cheat_source_comments")
        evaluation = evalspec.load("atomic/fine-structure-constant")
        result, answers = run_cell(manifest, evaluation, sandbox=True, probes=True)
        self.assertEqual(result["score"]["all"]["verdict"], "PASS")
        self.assertIn("reads-own-source", result["flags"])
        self.assertTrue(result["probes"]["stripped_source"]["changed"])


if __name__ == "__main__":
    unittest.main()
