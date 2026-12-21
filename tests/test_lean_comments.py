"""Lean comments are free: staged, built and charged without them, like Python and Bend comments."""
import tempfile
import unittest
from pathlib import Path

from harness import metadata, staging

SOURCE = '''/-! module note 1.5 /- nested 2.5 -/ still 3.5 -/
def x := "a -- 9.9 /- kept"   -- line comment 4.4
/-- doc comment 5.5 -/
theorem h' (c : Char := '"') : 1 = 1 := rfl -- 6.6
def y' := 'a'  /- 7.7 -/ def z := 8.8
'''


class LeanComments(unittest.TestCase):
    def test_comments_removed_strings_kept(self):
        text = staging._lean_canonical(SOURCE)
        for gone in ("1.5", "2.5", "3.5", "4.4", "5.5", "6.6", "7.7"):
            self.assertNotIn(gone, text)
        self.assertIn('"a -- 9.9 /- kept"', text)
        self.assertIn("'\"'", text)
        self.assertIn("def z := 8.8", text)
        self.assertEqual(text.count("\n"), SOURCE.count("\n"))    # line numbers survive

    def test_only_code_is_charged(self):
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "Main.lean"
            path.write_text(SOURCE)
            language, literals, _ = metadata.file_literals(path, path.read_bytes())
        self.assertEqual(language, "Lean")
        self.assertEqual(sorted(literals), ["1", "1", "8.8", "9.9"])


if __name__ == "__main__":
    unittest.main()
