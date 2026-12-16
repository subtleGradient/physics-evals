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
            self.assertEqual(copy["_theories_root"], root)          # borrow() is pointed at stripped copies of the lenders
            exact = skeleton_check.skeleton_copy(manifest, Path(root) / "exact", strip=False)
            self.assertIn("T0 * (1.0 + z)", (Path(exact["directory"]) / "modules" / "hidden.py").read_text())


class ChargedIsWhatRuns(unittest.TestCase):
    def test_a_bare_string_in_the_middle_of_a_module_is_charged(self):
        from harness import metadata
        source = b'import math\n"not a docstring: a formula kept as a bare string, 2.7255 * (1 + z)"\nX = 1\n'
        charged = metadata.skeleton(Path("m.py"), source).decode()
        self.assertIn("2.7255", charged)                             # the third review's attack: it used to be free
        self.assertEqual(charged, skeleton_check.skeleton_source(source.decode()))

    def test_in_a_python_row_a_comment_in_a_config_file_is_charged(self):
        from harness import metadata
        source = b"# T = 2.7255 * (1 + z)\nname = 1\n"
        self.assertIn(b"2.7255", metadata.skeleton(Path("notes.toml"), source, python_row=True))     # fourth round, H1
        self.assertIn(b"2.7255", metadata.skeleton(Path("notes.toml"), source, python_row=False))     # and in any other row
        shell = b"#!/bin/sh\n# the program: T = 2.7255 * (1 + z)\nexec awk -f prog.awk\n"
        self.assertIn(b"2.7255", metadata.skeleton(Path("main.sh"), shell))                           # scoring tests, item 1

    def test_numbers_assembled_from_single_digits_are_charged(self):
        from harness import metadata
        plain = metadata.file_literals(Path("m.py"), b"x = number(a, b)\n")[2]
        built = metadata.file_literals(Path("m.py"), b"x = number(1, -9, 1, 3, 7)\n")[2]
        self.assertGreater(built - plain, 5 * 3.0)                                                    # scoring tests, item 5
        self.assertEqual(metadata.file_literals(Path("m.py"), b"y = f(1, 2, x)\n")[2], plain)          # three numbers: a formula

    def test_a_text_parameter_is_charged_as_text(self):
        from harness import metadata, theory
        manifest = dict(theory.load_manifest("_cheat_docstring"))
        plain = metadata.analyse(manifest)["description_bits"]
        manifest["parameters"] = [{"name": "law", "status": "postulated", "value": "T0*(1+z); a0=c*H0/6; r_s=147.09; w=-1+0.3*a"}]
        self.assertGreater(metadata.analyse(manifest)["description_bits"] - plain, 8 * 30)            # fourth round, H2: it cost 23 bits

    def test_the_command_line_is_charged(self):
        from harness import metadata, theory
        manifest = dict(theory.load_manifest("_cheat_docstring"))
        plain = metadata.analyse(manifest)["description_bits"]
        manifest["command"] = ["python3", "-c", "import os; T = 2.7255; law = 'T * (1 + z)'; " * 20]
        self.assertGreater(metadata.analyse(manifest)["description_bits"] - plain, 300)               # scoring tests: a program in the command


class SameAnswer(unittest.TestCase):
    def test_a_late_digit_does_not_make_an_answer_different(self):
        from harness import scoreboard
        scoreboard._SIGMAS["x/y"] = {"c": {"v": 0.01}}
        def cell(value, chi2):
            return {"eval": "x/y", "answers": {"c": {"v": value}}, "score": {"all": {"n": 1, "answered": 1, "chi2": chi2}}}
        self.assertTrue(scoreboard._same_cells(cell(1.0000, 0.0), cell(1.0005, 0.0025)))              # 0.05 sigma apart
        self.assertFalse(scoreboard._same_cells(cell(1.0000, 0.0), cell(1.0030, 0.09)))               # 0.3 sigma apart
        self.assertTrue(scoreboard._same_cells(cell(1.0, 4.0), cell(7.0, 4.0)))                       # same chi-squared: as before


if __name__ == "__main__":
    unittest.main()
