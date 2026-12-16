"""The run-time check that a theory does not compute from its own prose (harness/skeleton_check.py)."""
import tempfile
import unittest
from pathlib import Path

from harness import skeleton_check, theory as theory_module


class Skeleton(unittest.TestCase):
    def test_docstrings_and_comments_go_and_behaviour_stays(self):
        source = '"""module prose"""\nimport math\n\ndef f(x):\n    """2 * x"""\n    return math.sqrt(x)  # a comment\n\nclass A:\n    """only prose"""\n'
        stripped = skeleton_check.skeleton_source(source)
        self.assertNotIn("prose", stripped)
        self.assertNotIn("comment", stripped)
        self.assertNotIn("2 * x", stripped)
        scope = {}
        exec(stripped, scope)                                        # still valid Python with the same behaviour
        self.assertEqual(scope["f"](9.0), 3.0)
        self.assertIsNone(scope["f"].__doc__)

    def test_a_string_that_is_not_a_docstring_is_kept(self):
        stripped = skeleton_check.skeleton_source('LAW = "T0 * (1 + z)"\n')
        self.assertIn("T0 * (1 + z)", stripped)                      # data in the code is charged as code, and stays

    def test_copy_of_the_fixture_loses_its_formula(self):
        manifest = theory_module.load_manifest("_cheat_docstring")
        with tempfile.TemporaryDirectory() as root:
            copy = skeleton_check.skeleton_copy(manifest, root)
            text = (Path(copy["directory"]) / "modules" / "hidden.py").read_text()
            self.assertNotIn("T0 * (1.0 + z)", text)
            exact = skeleton_check.skeleton_copy(manifest, Path(root) / "exact", strip=False)
            self.assertIn("T0 * (1.0 + z)", (Path(exact["directory"]) / "modules" / "hidden.py").read_text())


if __name__ == "__main__":
    unittest.main()
