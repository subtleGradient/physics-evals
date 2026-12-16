"""The HTML board (harness/html.py) renders from a small board and contains what the page promises."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from harness import html as board_html  # noqa: E402


def small_board():
    theories = [
        {"theory": "status-quo", "kind": "status-quo", "version": "0.1", "breadth": 0.9, "counted_PASS": 2, "knob_bits": 1000.0, "runtime_fit_bits": 0.0,
         "net_bits": 100.0, "matched_bits": 1100.0, "flags": ["in-sample"], "summary": "The consensus.",
         "versus_reference": {"answers": 3, "identical": 3, "better": 0, "better_unqualified": 0, "same": 0, "worse": 0, "differ_firm_pass": 0, "reference_silent": 0, "own_stated": 0},
         "PASS": 2, "PARTIAL": 0, "TENSION": 0, "FAIL": 1, "ABSTAIN": 0, "ERROR": 0, "packs": {}},
        {"theory": "toy-ether", "kind": "historical", "version": "1", "breadth": 0.3, "counted_PASS": 1, "knob_bits": 0.0, "runtime_fit_bits": 10.0,
         "net_bits": 5.0, "matched_bits": 15.0, "flags": [], "summary": "A toy <b>medium</b>.",
         "versus_reference": {"answers": 2, "identical": 1, "better": 0, "better_unqualified": 0, "same": 0, "worse": 1, "differ_firm_pass": 0, "reference_silent": 0, "own_stated": 0},
         "PASS": 1, "PARTIAL": 0, "TENSION": 0, "FAIL": 1, "ABSTAIN": 1, "ERROR": 0, "packs": {}},
        {"theory": "_noise", "kind": "fixture", "version": "1", "breadth": 0.0, "counted_PASS": 0, "knob_bits": 0.0, "runtime_fit_bits": 0.0,
         "net_bits": 0.0, "matched_bits": 0.0, "flags": ["nondeterministic"], "summary": "Noise.",
         "versus_reference": {"answers": 3, "identical": 0, "better": 0, "better_unqualified": 0, "same": 0, "worse": 3, "differ_firm_pass": 0, "reference_silent": 0, "own_stated": 0},
         "PASS": 0, "PARTIAL": 0, "TENSION": 0, "FAIL": 3, "ABSTAIN": 0, "ERROR": 0, "packs": {}},
        {"theory": "_cheat_table", "kind": "fixture", "version": "1", "breadth": 1.0, "counted_PASS": 3, "knob_bits": 5000.0, "runtime_fit_bits": 0.0,
         "net_bits": -4000.0, "matched_bits": 1000.0, "flags": ["lookup-like"], "flags_all": ["lookup-like"], "gdf_all": 0.0, "summary": "A table.",
         "versus_reference": {"answers": 3, "identical": 0, "better": 1, "better_unqualified": 0, "same": 2, "worse": 0, "differ_firm_pass": 3, "reference_silent": 0, "own_stated": 0},
         "PASS": 3, "PARTIAL": 0, "TENSION": 0, "FAIL": 0, "ABSTAIN": 0, "ERROR": 0, "packs": {}},
    ]
    evals = [{"id": "gravity/deflection", "title": "Light bent by the Sun", "counts": True, "observable": "light.deflection"},
             {"id": "gravity/redshift", "title": "Clocks in a potential", "counts": False, "observable": "clock.gravitational_redshift"},
             {"id": "lorentz/isotropy", "title": "Michelson & Morley", "counts": True, "observable": "lorentz.light_speed_anisotropy"}]

    def cell(verdict, closeness, **extra):
        base = {"verdict": verdict, "closeness": closeness, "chi2_per_dof": 1.2, "sigma": 0.8, "n": 4, "marginal": None, "flags": [], "holdout": None, "probes": {}, "versus_reference": None}
        base.update(extra)
        return base

    cells = {
        "status-quo::gravity/deflection": cell("PASS", 0.99, versus_reference="identical"),
        "status-quo::gravity/redshift": cell("PASS", 0.98, marginal=["TENSION if errors were 10% smaller"]),
        "status-quo::lorentz/isotropy": cell("FAIL", -0.1, chi2_per_dof=40.0, sigma=9.0, flags=["in-sample"]),
        "toy-ether::gravity/deflection": cell("TENSION", 0.7, versus_reference="worse"),
        "toy-ether::gravity/redshift": cell("OUT_OF_SCOPE", 0.0),
        "toy-ether::lorentz/isotropy": cell("ABSTAIN", 0.0),
        "_noise::gravity/deflection": cell("FAIL", 0.01),
        "_noise::gravity/redshift": cell("PARTIAL", 0.3),
        "_noise::lorentz/isotropy": cell("ERROR", 0.0),
        "_cheat_table::gravity/deflection": cell("PASS", 1.0),
        "_cheat_table::gravity/redshift": cell("SOMETHING_NEW", 0.5),
        "_cheat_table::lorentz/isotropy": cell("PASS", 1.0),
    }
    return {"generated": "2026-01-01T00:00:00+0000", "commit": "abc1234", "reference": "status-quo", "packs": ["gravity", "lorentz"],
            "evals": evals, "theories": theories, "cells": cells}


class HtmlBoard(unittest.TestCase):
    def setUp(self):
        self.board = small_board()
        self.page = board_html.render(self.board)

    def test_is_one_self_contained_file(self):
        self.assertTrue(self.page.startswith("<!DOCTYPE html>"))
        for external in ("<link", "src=\"http", "fetch(", "XMLHttpRequest", "@import"):
            self.assertNotIn(external, self.page)
        self.assertIn('<script id="board-data" type="application/json">', self.page)
        start = self.page.index('type="application/json">') + len('type="application/json">')
        embedded = json.loads(self.page[start:self.page.index("</script>", start)])
        self.assertEqual(embedded["commit"], "abc1234")
        self.assertEqual(embedded["cells"]["toy-ether::gravity/deflection"]["verdict"], "TENSION")

    def test_every_theory_and_eval_is_named(self):
        for row in self.board["theories"]:
            self.assertIn(row["theory"], self.page)
        for entry in self.board["evals"]:
            self.assertIn(entry["id"], self.page)
            self.assertIn(entry["title"], self.page)
        self.assertIn("(not counted)", self.page)

    def test_sticky_headers(self):
        self.assertIn("table.matrix thead th { position: sticky; top: 0;", self.page)
        self.assertIn("table.matrix tbody th { position: sticky; left: 0;", self.page)
        self.assertIn("th.corner { left: 0; z-index: 3;", self.page)
        self.assertIn("Generated 2026-01-01T00:00:00+0000", self.page)
        self.assertIn("<code>abc1234</code>", self.page)

    def test_cell_styles(self):
        style = board_html.cell_style
        cells = self.board["cells"]
        self.assertEqual(style(cells["status-quo::gravity/deflection"]), "IDENTICAL")
        self.assertEqual(style(cells["status-quo::gravity/redshift"]), "PASS?")
        self.assertEqual(style(cells["status-quo::lorentz/isotropy"]), "FAIL")
        self.assertEqual(style(cells["toy-ether::gravity/deflection"]), "TENSION")
        self.assertEqual(style(cells["toy-ether::gravity/redshift"]), "OUT_OF_SCOPE")
        self.assertEqual(style(cells["toy-ether::lorentz/isotropy"]), "ABSTAIN")
        self.assertEqual(style(cells["_noise::gravity/redshift"]), "PARTIAL")
        self.assertEqual(style(cells["_noise::lorentz/isotropy"]), "ERROR")
        self.assertEqual(style(cells["_cheat_table::gravity/deflection"]), "PASS")
        self.assertEqual(style(cells["_cheat_table::gravity/redshift"]), "OTHER")
        self.assertEqual(style(None), "ABSTAIN")
        for key in ("out of scope", "no answer", "= 99%", "98% <small>?</small>", "FAIL"):
            self.assertIn(key, self.page)
        title = board_html.cell_title("status-quo", "lorentz/isotropy", cells["status-quo::lorentz/isotropy"])
        self.assertIn("χ²/dof: 40.00", title)
        self.assertIn("sigma: 9.0", title)
        self.assertIn("flags: in-sample", title)
        self.assertIn("TENSION if errors were 10% smaller", board_html.cell_title("status-quo", "gravity/redshift", cells["status-quo::gravity/redshift"]))

    def test_cheats_are_kept_out_of_the_matrix(self):
        matrix = self.page[self.page.index('<table class="matrix">'):self.page.index("</table>", self.page.index('<table class="matrix">'))]
        self.assertNotIn("_cheat_table", matrix)
        self.assertIn("_noise", matrix)
        self.assertIn("Red-team fixtures", self.page)
        self.assertIn("_cheat_table", self.page)
        self.assertIn("&lt;b&gt;medium&lt;/b&gt;", self.page)            # summaries are escaped

    def test_frontier(self):
        # (bits told, closeness): B dominates C (fewer bits, more closeness); A and B are the frontier; D is dominated by B.
        front = board_html.frontier([(1.0, 0.2, "A"), (10.0, 0.6, "B"), (20.0, 0.5, "C"), (10.0, 0.4, "D")])
        self.assertEqual([name for _, _, name in front], ["A", "B"])
        svg, names = board_html.pareto_svg(self.board)
        self.assertIn("<svg", svg)
        self.assertNotIn("_noise", names)                               # fixtures are drawn but not on the frontier
        self.assertEqual(names, ["toy-ether", "status-quo"])

    def test_coverage_column_appears_when_the_board_has_it(self):
        self.assertNotIn("coverage: scope / answered", self.page)
        self.board["theories"][1]["coverage"] = {"counted": 2, "in_scope": 1, "answered": 1, "scope": 0.5, "answered_share": 0.5, "declared": False}
        page = board_html.render(self.board)
        self.assertIn("coverage: scope / answered", page)
        self.assertIn("50% / 50%*", page)

    def test_build_writes_the_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = board_html.build(path=Path(folder) / "scoreboard.html", board=self.board)
            self.assertTrue(path.exists())
            self.assertIn("toy-ether", path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
