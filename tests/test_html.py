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


def theory(name, kind, breadth, knob_bits, packs, blessed=False, **versus):
    return {"theory": name, "kind": kind, "summary": f"the summary of {name} <with> markup", "breadth": breadth, "knob_bits": knob_bits,
            "runtime_fit_bits": 0.0, "packs": packs, "counted_PASS": sum(entry["PASS"] for entry in packs.values()),
            "blessed": blessed, "tags": ["blessed"] if blessed else [],
            "versus_blessed": dict({"answers": 0, "identical": 0, "better": 0, "same": 0, "worse": 0}, **versus)}


def cell(verdict, closeness=0.5, **more):
    return dict({"verdict": verdict, "marginal": None, "closeness": closeness, "chi2_per_dof": 1.2, "sigma": 0.7, "n": 2, "flags": [],
                 "versus_blessed": None}, **more)


def best(name, verdict, closeness, firm=(), **more):
    """A cell of the blessed column, as harness/scoreboard.py writes it."""
    return dict(cell(verdict, closeness, **more), theory=name, firm=list(firm))


def tiny_board():
    """Two packs and three evals; two blessed theories (no status quo: a blessed set), a rival that knows only gravity, and
    the usual fixtures."""
    return {
        "generated": "2026-01-01T00:00:00+0000", "commit": "abc1234", "packs": ["atomic", "gravity"],
        "blessed": ["general-relativity", "quantum-theory"],
        "blessed_cells": {"atomic/hydrogen": best("quantum-theory", "FAIL", 0.8, sigma=20.0, flags=["approximate"]),
                          "gravity/mercury": best("general-relativity", "PASS", 1.0, firm=["general-relativity"]),
                          "gravity/mercury-again": best("general-relativity", "PASS", 1.0, marginal=True)},
        "evals": [{"id": "atomic/hydrogen", "title": "Hydrogen levels", "counts": True},
                  {"id": "gravity/mercury", "title": "Perihelion of Mercury", "counts": True},
                  {"id": "gravity/mercury-again", "title": "The same data again", "counts": False}],
        "theories": [
            theory("lean-rival", "alternative", 0.5, 0.0, {"atomic": pack(0.0, 0, 0, 1), "gravity": pack(1.0, 1, 1, 1)}, answers=1, identical=1),
            theory("general-relativity", "established", 0.9, 300.0, {"atomic": pack(0.0, 0, 0, 1), "gravity": pack(1.0, 1, 1, 1)}, blessed=True,
                   answers=1, blessed_silent=1),
            theory("quantum-theory", "established", 0.4, 200.0, {"atomic": pack(0.8, 0, 1, 1), "gravity": pack(0.0, 0, 0, 1)}, blessed=True,
                   answers=1, blessed_silent=1),
            theory("told-more-knows-less", "historical", 0.2, 900.0, {"atomic": pack(0.4, 0, 1, 1), "gravity": pack(0.0, 0, 1, 1)}, answers=2, worse=2),
            theory("_oracle", "fixture", 1.0, 90000.0, {"atomic": pack(1.0, 1, 1, 1), "gravity": pack(1.0, 1, 1, 1)}, answers=2),
            theory("_noise", "fixture", 0.0, 0.0, {"atomic": pack(0.0, 0, 1, 1), "gravity": pack(0.0, 0, 1, 1)}, answers=2),
            theory("_cheat_table", "fixture", 1.0, 10.0, {}),
        ],
        "cells": {
            "quantum-theory::atomic/hydrogen": cell("FAIL", 0.8, sigma=20.0, flags=["approximate"], versus_blessed="blessed_silent"),
            "general-relativity::gravity/mercury": cell("PASS", 1.0, versus_blessed="blessed_silent"),
            "general-relativity::gravity/mercury-again": cell("PASS", 1.0, marginal=True, versus_blessed="blessed_silent"),
            "lean-rival::atomic/hydrogen": cell("ABSTAIN", 0.0, n=0, sigma=None, chi2_per_dof=None),
            "lean-rival::gravity/mercury": cell("PASS", 1.0, versus_blessed="identical", blessed_row="general-relativity",
                                                flags=["borrows:general-relativity", "carries-answer"], carried=["43.1 in theory.py"]),
            # lean-rival has no cell at all for gravity/mercury-again: that must read as out of scope too
            "told-more-knows-less::atomic/hydrogen": cell("TENSION", 0.4, versus_blessed="better", blessed_row="quantum-theory"),
            "told-more-knows-less::gravity/mercury": cell("FAIL", -0.3, sigma=float("nan"), versus_blessed="worse", blessed_row="general-relativity"),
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
        self.assertIn('<td class="nh o">–</td>', hydrogen)   # out of scope: no hover text in the file; the page script names the cell
        self.assertIn('<td class="o">–</td>', hydrogen)
        self.assertIn("OUT OF SCOPE: not in the packs it claims; neutral", self.page)   # the words, once, in the page script
        self.assertIn('<td class="o">–</td>', again)                 # a missing cell is drawn the same, never blank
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
        self.assertIn('<td class="p" title="', mercury)   # the blessed theory of gravity passes firmly
        self.assertIn('<td class="nh p s c" title="', mercury)   # the rival's identical answer carries the '=' badge
        self.assertIn("CARRIES THE ANSWER", mercury)               # and the answer scan's finding is marked and spelled out
        self.assertIn("43.1 in theory.py", mercury)
        self.assertIn("<small><i>=</i>0.7σ</small>", mercury)
        self.assertIn('<td class="nh f"', mercury)
        self.assertIn('<td class="r"', mercury)                  # _noise, partial
        self.assertIn("20.0σ", self.row("hydrogen"))             # few numbers: the sigma is written in the cell
        self.assertIn("class=unc", self.row("mercury-again<small>not counted</small>"))

    def test_headline_switch(self):
        # Theories outside the short list are hidden by the checkbox, without script; the blessed rows and the fixtures stay.
        self.assertIn('<td class="nh f" title="', self.row("mercury"))
        self.assertIn('<td class="nh p s c" title="', self.row("mercury"))
        self.assertIn('<td class="p" title="', self.row("mercury"))
        self.assertIn('<td class="f" title="', self.row("hydrogen"))
        self.assertIn('<td class="r" title="', self.row("mercury"))
        self.assertIn("#headline-only:checked ~ table .nh{display:none}", self.page)
        self.assertLess(self.page.index('id="headline-only"'), self.page.index('<table class="board"'))

    def test_columns(self):
        head = self.board.split("</thead>", 1)[0]
        names = [part.split("</div>")[0].split("<div>")[1] for part in head.split('<th class="th')[1:]]
        # The blessed column first (a reference, not a row), then the blessed rows, the others, the fixtures last, no cheat.
        self.assertEqual(names, ["blessed: best of 2", "general-relativity", "quantum-theory", "lean-rival", "told-more-knows-less", "_oracle", "_noise"])
        self.assertNotIn("_cheat_table", self.page)
        self.assertIn("&lt;with&gt; markup", self.page)          # text from manifests is escaped

    def test_frontier_without_the_new_fields(self):
        # A board written before 'distinct_breadth' existed: the solid marker is the total.
        board = tiny_board()
        rows = html.ordered_theories(board)
        self.assertEqual([row["theory"] for row in html.frontier(rows, "closeness")], ["lean-rival", "general-relativity"])
        self.assertEqual([row["theory"] for row in html.frontier(rows, "firm")], ["lean-rival"])
        self.assertIn("<svg", self.page)
        self.assertIn("Frontier:", self.page)

    def test_the_blessed_column_names_the_theory_that_gave_each_cell(self):
        mercury, hydrogen = self.row("mercury"), self.row("hydrogen")
        self.assertRegex(mercury, r'<th[^>]*>mercury</th><td class="p bl" title="blessed · gravity/mercury&#10;PASS, from general-relativity')
        self.assertRegex(hydrogen, r'<th[^>]*>hydrogen</th><td class="f bl" title="blessed · atomic/hydrogen&#10;FAIL, from quantum-theory')
        self.assertIn("identical to the answer of the blessed row general-relativity", mercury)
        # One line under the short table; the column is a reference only: not a row of the tables, not on the chart.
        self.assertIn("between them pass <b>1</b> of the 2 counted evals firmly, fail 1", self.page)
        svg = self.page.split("<svg", 1)[1].split("</svg>", 1)[0]
        self.assertNotIn("best of", svg)
        self.assertNotIn("best of", self.summary)
        # The words the harness writes never name a status quo (scoreboard/FINDINGS.md, written by hand after a run, is left out).
        import re
        generated = re.sub(r'<p class="lead">.*?</p>', "", self.page, flags=re.S)
        generated = re.sub(r'<p class="meta">(?:(?!<p ).)*?</p><ul class="findings">.*?</ul>', "", generated, flags=re.S)
        self.assertNotIn("status quo", generated)
        self.assertNotIn("status-quo", generated)


def board_with_distinct():
    """The same board as the harness writes it now: what each theory says that no other blessed theory does, a pack of
    previews, an answer borrowed from a third theory, and the union fixture."""
    board = tiny_board()
    rows = {row["theory"]: row for row in board["theories"]}
    rows["lean-rival"]["distinct_breadth"] = 0.0                     # its one answer is a blessed row's
    rows["lean-rival"]["versus_blessed"]["distinct_firm_pass"] = 0
    rows["told-more-knows-less"]["distinct_breadth"] = 0.2
    rows["told-more-knows-less"]["versus_blessed"]["distinct_firm_pass"] = 0
    rows["general-relativity"]["distinct_breadth"] = 0.9             # no other blessed row answers its eval
    rows["general-relativity"]["versus_blessed"]["distinct_firm_pass"] = 1
    rows["quantum-theory"]["distinct_breadth"] = 0.0                 # it fails its one eval
    rows["quantum-theory"]["versus_blessed"]["distinct_firm_pass"] = 0
    board["theories"].append(theory("_patchwork", "fixture", 0.7, 3.0, {"atomic": pack(0.4, 0, 1, 1), "gravity": pack(1.0, 1, 1, 1)}, answers=2))
    board["evals"].append({"id": "matter/sound", "title": "Speed of sound in water", "counts": False})
    board["cells"]["quantum-theory::matter/sound"] = cell("PASS", 0.99)
    board["cells"]["told-more-knows-less::atomic/hydrogen"]["not_its_own"] = ["= bohr", "same calculation as bohr (declared)"]
    return board


class PageWithDistinct(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = board_with_distinct()
        cls.page = html.render(cls.data)
        cls.board = cls.page.split('<table class="board"', 1)[1]
        cls.summary = cls.page.split('<table class="summary"', 1)[1].split("</table>", 1)[0]

    def test_order_never_flatters_by_position(self):
        # The blessed rows, rows with a firm pass of their own, the other theories by closeness, rows built here,
        # then the fixtures with the patchwork first.
        names = [row["theory"] for row in html.ordered_theories(self.data)]
        self.assertEqual(names, ["general-relativity", "quantum-theory", "lean-rival", "told-more-knows-less", "_patchwork", "_oracle", "_noise"])
        built = dict(self.data, theories=[dict(row, built_here=row["theory"] == "lean-rival") for row in self.data["theories"]])
        names = [row["theory"] for row in html.ordered_theories(built)]
        self.assertLess(names.index("told-more-knows-less"), names.index("lean-rival"))     # rows built here come last among the theories

    def test_frontier_runs_through_what_differs(self):
        rows = html.ordered_theories(self.data)
        # The rival only repeats a blessed row: it is not on the frontier.  A blessed row is read like any other row.
        self.assertEqual([row["theory"] for row in html.frontier(rows, "closeness")], ["general-relativity"])
        self.assertEqual([row["theory"] for row in html.frontier(rows, "firm")], ["general-relativity"])
        by_name = {row["theory"]: row for row in rows}
        self.assertEqual(html.scores(by_name["lean-rival"], "closeness"), (50.0, 0.0))
        self.assertEqual(html.scores(by_name["general-relativity"], "firm"), (1.0, 1.0))
        self.assertEqual(html.scores(by_name["quantum-theory"], "firm"), (0.0, 0.0))
        self.assertEqual(html.scores(by_name["_oracle"], "firm"), (2.0, None))
        self.assertIn("solid</b> = the firm passes that are the row", self.page)
        self.assertNotIn("<b>Closeness.</b>", self.page)                                      # one panel: firm passes against description length
        self.assertIn("_patchwork</i> is such a union", self.page)

    def test_columns_that_differ(self):
        line = {name: next(text for text in self.summary.splitlines() if f"</span>{name}</th>" in text)
                for name in ("general-relativity", "quantum-theory", "lean-rival", "told-more-knows-less")}
        self.assertIn('class="dif">0.0%</td>', line["lean-rival"])                       # closeness it adds: the last column
        self.assertIn('class="dif">20.0%</td>', line["told-more-knows-less"])
        self.assertIn('class="dif"><b>0</b>', line["lean-rival"])                        # firm passes of its own: the second
        self.assertIn('class="dif"><b>1</b>', line["general-relativity"])               # a blessed row's own: no other blessed row passes there
        self.assertIn('class="dif"><b>0</b>', line["quantum-theory"])
        self.assertIn('<tr class="k-blessed">', self.summary)
        self.assertNotIn("is the reference", self.summary)
        self.assertNotIn(">all</td>", self.summary)

    def test_preview_pack_is_not_a_counted_pack(self):
        self.assertEqual(html.counted_packs(dict(self.data, packs=["atomic", "gravity", "matter"])), ["atomic", "gravity"])
        self.assertNotIn("#pack-matter", self.summary)
        self.assertIn('<tr class="pack preview" id="pack-matter">', self.board)
        self.assertIn("preview: no eval of this pack is counted", self.board)

    def test_badge_for_an_answer_that_is_not_its_own(self):
        hydrogen = next(line for line in self.board.splitlines() if ">hydrogen</th>" in line)
        self.assertIn("= not its own: = bohr; same calculation as bohr (declared)", hydrogen)
        self.assertRegex(hydrogen, r'<td class="nh t s" title="[^>]*>40<small><i>=</i>')


if __name__ == "__main__":
    unittest.main()
