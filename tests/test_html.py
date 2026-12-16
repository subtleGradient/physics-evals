"""The page in the repository root.  Run:  python3 -m unittest tests.test_html"""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from harness import html  # noqa: E402


def pack(closeness, passes, answered, evals):
    return {"closeness": closeness, "PASS": passes, "answered": answered, "evals": evals, "marginal": 0}


def theory(name, kind, breadth, knob_bits, packs, **versus):
    return {"theory": name, "kind": kind, "summary": f"the summary of {name} <with> markup", "breadth": breadth, "knob_bits": knob_bits,
            "runtime_fit_bits": 0.0, "packs": packs, "counted_PASS": sum(entry["PASS"] for entry in packs.values()),
            "versus_reference": dict({"answers": 0, "identical": 0, "better": 0, "same": 0, "worse": 0}, **versus)}


def cell(verdict, closeness=0.5, **more):
    return dict({"verdict": verdict, "marginal": None, "closeness": closeness, "chi2_per_dof": 1.2, "sigma": 0.7, "n": 2, "flags": [],
                 "versus_reference": None}, **more)


def tiny_board():
    """Two packs and three evals; a status quo that answers everything, a rival that knows only gravity, and the usual fixtures."""
    return {
        "generated": "2026-01-01T00:00:00+0000", "commit": "abc1234", "reference": "status-quo", "packs": ["atomic", "gravity"],
        "evals": [{"id": "atomic/hydrogen", "title": "Hydrogen levels", "counts": True},
                  {"id": "gravity/mercury", "title": "Perihelion of Mercury", "counts": True},
                  {"id": "gravity/mercury-again", "title": "The same data again", "counts": False}],
        "theories": [
            theory("lean-rival", "alternative", 0.5, 0.0, {"atomic": pack(0.0, 0, 0, 1), "gravity": pack(1.0, 1, 1, 1)}, answers=1, identical=1),
            theory("status-quo", "status-quo", 0.9, 500.0, {"atomic": pack(0.8, 0, 1, 1), "gravity": pack(1.0, 1, 1, 1)}, answers=2, identical=2),
            theory("told-more-knows-less", "historical", 0.2, 900.0, {"atomic": pack(0.4, 0, 1, 1), "gravity": pack(0.0, 0, 1, 1)}, answers=2, worse=2),
            theory("_oracle", "fixture", 1.0, 90000.0, {"atomic": pack(1.0, 1, 1, 1), "gravity": pack(1.0, 1, 1, 1)}, answers=2),
            theory("_noise", "fixture", 0.0, 0.0, {"atomic": pack(0.0, 0, 1, 1), "gravity": pack(0.0, 0, 1, 1)}, answers=2),
            theory("_cheat_table", "fixture", 1.0, 10.0, {}),
        ],
        "cells": {
            "status-quo::atomic/hydrogen": cell("FAIL", 0.8, sigma=20.0, flags=["approximate"]),
            "status-quo::gravity/mercury": cell("PASS", 1.0),
            "status-quo::gravity/mercury-again": cell("PASS", 1.0, marginal=True),
            "lean-rival::atomic/hydrogen": cell("ABSTAIN", 0.0, n=0, sigma=None, chi2_per_dof=None),
            "lean-rival::gravity/mercury": cell("PASS", 1.0, versus_reference="identical", flags=["borrows:status-quo", "carries-answer"],
                                                carried=["43.1 in theory.py"]),
            # lean-rival has no cell at all for gravity/mercury-again: that must read as out of scope too
            "told-more-knows-less::atomic/hydrogen": cell("TENSION", 0.4, versus_reference="better"),
            "told-more-knows-less::gravity/mercury": cell("FAIL", -0.3, sigma=float("nan"), versus_reference="worse"),
            "told-more-knows-less::gravity/mercury-again": cell("ERROR", 0.0, n=0),
            "_oracle::atomic/hydrogen": cell("PASS", 1.0), "_oracle::gravity/mercury": cell("PASS", 1.0),
            "_noise::atomic/hydrogen": cell("FAIL", 0.0), "_noise::gravity/mercury": cell("PARTIAL", 0.1),
            "_cheat_table::gravity/mercury": cell("PASS", 1.0),
        },
    }


class Page(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with tempfile.TemporaryDirectory() as folder:
            path = html.write_index(tiny_board(), Path(folder) / "index.html")
            cls.page = path.read_text(encoding="utf-8")
        cls.board = cls.page.split('<table class="board"', 1)[1]
        cls.summary = cls.page.split('<table class="summary"', 1)[1].split("</table>", 1)[0]

    def row(self, label):
        return next(line for line in self.board.splitlines() if f">{label}<" in line or f">{label}</th>" in line)

    def test_self_contained(self):
        for needle in ("http://www.w3.org/2000/svg",):
            self.assertIn(needle, self.page)                     # the namespace is the only URL on the page
        text = self.page.replace("http://www.w3.org/2000/svg", "")
        for forbidden in ("http://", "https://", "<link", "src=", "@import", "url("):
            self.assertNotIn(forbidden, text)

    def test_sticky_headers(self):
        self.assertRegex(self.page, r"table\.board thead th\{position:sticky;top:0")
        self.assertRegex(self.page, r"table\.board tbody th\{position:sticky;left:0")
        self.assertRegex(self.page, r"table\.summary thead th\{position:sticky;top:0")

    def test_out_of_scope_is_never_blank(self):
        # An abstention and a missing cell are both drawn as out of scope, and say so.
        hydrogen, again = self.row("hydrogen"), self.row("mercury-again<small>not counted</small>")
        self.assertIn('<td class="o" title="lean-rival · atomic/hydrogen', hydrogen)
        self.assertIn("OUT OF SCOPE: the theory declines to answer", hydrogen)
        self.assertIn("OUT OF SCOPE: no answer on record", again)
        self.assertNotIn("<td></td>", self.page)
        self.assertNotIn('<td class=""></td>', self.page)
        # In the table of theories the rival's atomic pack is out of scope, in words.
        rival = next(line for line in self.summary.splitlines() if "lean-rival" in line)
        self.assertIn('class="pk o"', rival)
        self.assertIn("out of scope", rival)

    def test_verdict_classes(self):
        mercury = self.row("mercury")
        self.assertEqual(html.classify(None), "o")
        self.assertEqual(html.classify({"verdict": "ABSTAIN"}), "o")
        self.assertEqual(html.classify({"verdict": "PASS", "marginal": True}), "m")
        self.assertIn('<td class="p"', mercury)                  # the status quo passes firmly
        self.assertIn('<td class="p s c" title="lean-rival', mercury)   # the rival's identical answer carries the '=' badge
        self.assertIn("CARRIES THE ANSWER", mercury)               # and the answer scan's finding is marked and spelled out
        self.assertIn("43.1 in theory.py", mercury)
        self.assertIn("<small><i>=</i>0.7σ</small>", mercury)
        self.assertIn('<td class="nh f"', mercury)
        self.assertIn('<td class="r"', mercury)                  # _noise, partial
        self.assertIn("20.0σ", self.row("hydrogen"))             # few numbers: the sigma is written in the cell
        self.assertIn("class=unc", self.row("mercury-again<small>not counted</small>"))

    def test_headline_switch(self):
        # The rival is on the frontier and so stays under 'headline theories only'; the also-ran is hidden by the checkbox, without script.
        self.assertIn('<td class="nh f" title="told-more-knows-less', self.row("mercury"))
        self.assertNotIn('class="nh', self.row("mercury").split('<td class="nh f" title="told-more-knows-less')[0])
        self.assertIn("#headline-only:checked ~ table .nh{display:none}", self.page)
        self.assertLess(self.page.index('id="headline-only"'), self.page.index('<table class="board"'))

    def test_columns(self):
        head = self.board.split("</thead>", 1)[0]
        names = [part.split("</div>")[0].split("<div>")[1] for part in head.split('<th class="th')[1:]]
        self.assertEqual(names, ["status-quo", "lean-rival", "told-more-knows-less", "_oracle", "_noise"])   # reference first, fixtures last, no cheat
        self.assertNotIn("_cheat_table", self.page)
        self.assertIn("&lt;with&gt; markup", self.page)          # text from manifests is escaped

    def test_own_answers(self):
        rows = {row["theory"]: row for row in tiny_board()["theories"]}
        self.assertEqual(html.own_share(rows["lean-rival"], "status-quo"), (0, 1, 0.0))            # its one answer is the status quo's: hollow
        self.assertEqual(html.own_share(rows["told-more-knows-less"], "status-quo"), (2, 2, 1.0))
        self.assertEqual(html.own_share(rows["status-quo"], "status-quo"), (2, 2, 1.0))            # the reference is its own
        rival = next(line for line in self.summary.splitlines() if "lean-rival" in line)
        self.assertIn('0<span class="of"> of 1</span>', rival)

    def test_frontier(self):
        rows = html.ordered_theories(tiny_board())
        self.assertEqual([row["theory"] for row in html.frontier(rows)], ["lean-rival", "status-quo"])
        self.assertIn("<svg", self.page)
        self.assertIn("Frontier: lean-rival, status-quo.", self.page)
        self.assertEqual([row["theory"] for row in html.frontier(rows, html._firm)], ["lean-rival"])   # one firm pass each, the rival told less


if __name__ == "__main__":
    unittest.main()
