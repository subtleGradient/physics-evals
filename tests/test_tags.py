"""The manifest fields of turn 5 (docs/TAGS.md, docs/DECOMPOSITION.md): tags, scope, extends, the retired kinds, and the
rule that a row borrows only from a row it extends."""
import contextlib
import io
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from harness import paths, theory  # noqa: E402


class Manifests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pe-tags-"))
        self.saved = paths.THEORIES
        paths.THEORIES = self.tmp

    def tearDown(self):
        paths.THEORIES = self.saved
        shutil.rmtree(self.tmp, ignore_errors=True)

    def write(self, name, **fields):
        manifest = {"name": name, "version": "0", "summary": "a test row", "command": ["true"]}
        manifest.update(fields)
        (self.tmp / name).mkdir(parents=True, exist_ok=True)
        (self.tmp / name / "theory.yaml").write_text(yaml.safe_dump(manifest), encoding="utf-8")

    def load(self, name, **fields):
        self.write(name, **fields)
        return theory.load_manifest(name)

    def test_tags_scope_and_extends_are_read(self):
        self.write("parent", tags=["research"])
        row = self.load("child", tags=["research", "built-here", "domain:gravity", "era:1975-today"], scope=["gravity"], extends="parent")
        self.assertEqual(row["extends"], ["parent"])
        self.assertEqual(row["scope"], ["gravity"])
        self.assertIn("extends:parent", row["tags"])                    # written by the harness from extends:
        self.assertEqual(row["standing"], "research")
        self.assertFalse(row["blessed"])
        self.assertTrue(row["built_here"])                              # the tag built-here sets the old flag

    def test_exactly_one_standing_tag(self):
        self.assertTrue(self.load("ok", tags=["blessed", "domain:gravity"])["blessed"])
        for bad in (["blessed", "research"], ["built-here"], [], ["blessed", "blessed"]):
            with self.subTest(tags=bad), self.assertRaises(theory.TheoryError):
                self.load("bad", tags=bad)

    def test_unknown_tags_and_hand_written_extends_tags_are_refused(self):
        for bad in (["blessed", "consensus"], ["blessed", "extends:ok"], ["blessed", "domain:"], "blessed research"):
            with self.subTest(tags=bad), self.assertRaises(theory.TheoryError):
                self.load("bad", tags=bad)
        with self.assertRaises(theory.TheoryError):
            self.load("orphan", tags=["research"], extends="nobody")

    def test_the_vocabulary_is_the_one_in_docs_tags(self):
        plain, prefixes = theory.tag_vocabulary()
        self.assertLessEqual(set(theory.STANDING_TAGS), plain)
        self.assertIn("built-here", plain)
        self.assertEqual(set(prefixes), {"domain:", "era:", "extends:"})

    def test_a_row_without_tags_still_loads(self):
        row = self.load("old", kind="alternative")
        self.assertTrue(row["untagged"])
        self.assertEqual(row["tags"], [])
        self.assertFalse(row["blessed"])

    def test_retired_kinds_load_as_established(self):
        part = self.load("part", kind="status-quo-part")
        self.assertEqual((part["kind"], part["retired_kind"], part["blessed"]), ("established", "status-quo-part", True))
        retagged = self.load("retagged", kind="status-quo-part", tags=["superseded"])
        self.assertFalse(retagged["blessed"])                           # declared tags win over the transition rule
        combined = self.load("combined", kind="status-quo")
        self.assertEqual(combined["kind"], "established")
        self.assertFalse(combined["blessed"])                           # the old combined row is never blessed by default
        self.assertEqual(theory.blessed_names(["part", "retagged", "combined"]), ["part"])

    def test_a_row_borrows_only_from_a_row_it_extends(self):
        self.write("lender", tags=["blessed"])
        self.write("other", tags=["research"])
        version = self.load("version", tags=["research"], extends="lender", borrows=["lender"])
        bolted = self.load("bolted", tags=["research"], extends="other", borrows=["lender", "other"])
        per_observable = self.load("per-observable", tags=["fringe"], observables={"x.y": {"status": "derived", "borrows": "lender"}})
        fixture = self.load("_cheat_borrow", borrows=["lender"])
        tagged_fixture = self.load("control", tags=["fixture"], borrows=["lender"])
        self.assertEqual(theory.bolt_ons(version), [])
        self.assertEqual(theory.bolt_ons(bolted), ["lender"])
        self.assertEqual(theory.bolt_ons(per_observable), ["lender"])
        self.assertEqual(theory.bolt_ons(fixture), [])                  # fixtures borrow to test the harness
        self.assertEqual(theory.bolt_ons(tagged_fixture), [])
        # Not an error yet: the rows load, and discover() names the offenders in one warning.
        theory._WARNED.clear()
        errors = io.StringIO()
        with contextlib.redirect_stderr(errors):
            names = theory.discover()
        self.assertIn("bolted", names)
        self.assertIn("per-observable", names)
        warning = next(line for line in errors.getvalue().splitlines() if "do not extend" in line)
        self.assertIn("bolted <- lender", warning)
        self.assertIn("per-observable <- lender", warning)
        self.assertNotIn("version <-", warning)
        self.assertNotIn("_cheat_borrow", warning)

    def test_no_reference_row_is_needed(self):
        # The harness has no single reference row any more: no status-quo directory, and nothing refuses to load.
        self.write("a", tags=["blessed"])
        self.write("b", tags=["fringe"])
        self.assertFalse((paths.THEORIES / "status-quo").exists())
        self.assertFalse(hasattr(theory, "REFERENCE"))
        self.assertEqual(theory.blessed_names(), ["a"])


if __name__ == "__main__":
    unittest.main()
