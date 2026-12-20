"""The description length: borrowing is not free, and style is not charged."""
import tempfile
import unittest
from pathlib import Path

from harness import complexity, ledger


class Canonical(unittest.TestCase):
    def test_comments_docstrings_and_layout_cost_nothing(self):
        terse = b"def f(x):\n    return 2*x\n"
        verbose = b'"""A module."""\n\n\ndef f(x):\n    """Twice x."""\n    # double it\n    return 2 * x\n'
        path = Path("m.py")
        self.assertEqual(complexity.canonical_source(path, terse), complexity.canonical_source(path, verbose))

    def test_a_longer_law_costs_more(self):
        path = Path("m.py")
        short = complexity._bits([complexity.canonical_source(path, b"def f(x):\n    return x\n")])
        long = complexity._bits([complexity.canonical_source(path, b"def f(x):\n    return x + 0.5 * x**2 - x**3 / 6 + x**4 / 24\n")])
        self.assertGreater(long, short)


class Eras(unittest.TestCase):
    def test_years_fall_in_one_era_each(self):
        self.assertEqual(ledger.era_of(1687), "before 1800")
        self.assertEqual(ledger.era_of(1887), "1800-1899")
        self.assertEqual(ledger.era_of(1915), "1900-1929")
        self.assertEqual(ledger.era_of(1957), "1930-1974")
        self.assertEqual(ledger.era_of(2015), "1975-today")
        self.assertIsNone(ledger.era_of(None))


class Badges(unittest.TestCase):
    def row(self, name, **extra):
        base = {"theory": name, "kind": "alternative", "counted_PASS": 0, "FAIL": 0, "versus_blessed": {"answers": 0},
                "complexity": {"description_bits": 10000.0, "imported_share": 0.0}, "claims": None, "eras": {}}
        base.update(extra)
        return base

    def test_a_superseded_draft_and_a_fixture_win_nothing(self):
        rows = [self.row("general-relativity", kind="established", blessed=True, counted_PASS=30, versus_blessed={"answers": 30}),
                self.row("draft", counted_PASS=40, superseded_by="later"),
                self.row("_oracle", kind="fixture", counted_PASS=52)]
        winners = {badge["badge"]: badge["theory"] for badge in ledger.badges(rows)}
        self.assertEqual(winners["least likely to get you fired if you pretend to believe it"], "general-relativity")
        self.assertNotIn("draft", winners.values())
        self.assertNotIn("_oracle", winners.values())


if __name__ == "__main__":
    unittest.main()
