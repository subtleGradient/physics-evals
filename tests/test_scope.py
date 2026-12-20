"""Binding scope (harness/scope.py, docs/SCORING.md 'Scope'): a theory is judged within the packs it claims.

  - a counted eval of a claimed pack that the row does not answer is an owned gap; one it abstains on with a reason
    starting 'todo:' is a TODO; one it has no result for, or an engineering library is not installed for, is not run;
  - outside the claimed packs an abstention is neutral ('out');
  - answering one counted eval of a pack claims the pack, whatever `scope:` says (so `scope: []` with answers is defined);
  - the page draws these states apart, and the scope charts judge each row on the evals of its own scope.
Run:  python3 -m unittest tests.test_scope"""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from harness import html, paths, scope, scoreboard  # noqa: E402

COUNTED = ["gravity/a", "gravity/b", "gravity/c", "atomic/a", "atomic/b", "quantum/a"]


class States(unittest.TestCase):
    def test_cell_state(self):
        self.assertEqual(scope.cell_state("PASS", None, None, True), "firm")
        self.assertEqual(scope.cell_state("PASS", ["holdout"], None, True), "rest")      # a marginal pass is not firm
        self.assertEqual(scope.cell_state("TENSION", None, None, True), "rest")
        self.assertEqual(scope.cell_state("ERROR", None, None, True), "rest")
        self.assertEqual(scope.cell_state("FAIL", None, None, True), "fail")
        self.assertEqual(scope.cell_state("ABSTAIN", None, "observable not implemented", True), "gap")
        self.assertEqual(scope.cell_state("ABSTAIN", None, "  TODO: a formula from the loop", True), "todo")
        self.assertEqual(scope.cell_state("ABSTAIN", None, "library not installed: camb", True), "unrun")
        self.assertEqual(scope.cell_state(None, None, None, True), "unrun")
        for verdict in ("ABSTAIN", None, "FAIL", "PASS"):                                 # outside the scope: neutral
            self.assertEqual(scope.cell_state(verdict, None, "todo: later", False), "out")

    def test_answering_claims_the_pack(self):
        verdicts = {"gravity/a": "PASS", "atomic/a": "ABSTAIN", "quantum/a": "ERROR"}
        self.assertEqual(scope.claimed_packs([], verdicts, COUNTED), (["gravity", "quantum"], ["gravity", "quantum"]))
        self.assertEqual(scope.claimed_packs(["atomic"], verdicts, COUNTED), (["atomic", "gravity", "quantum"], ["gravity", "quantum"]))
        # an answer to an eval that is not counted claims nothing
        self.assertEqual(scope.claimed_packs([], {"matter/x": "PASS"}, COUNTED), ([], []))

    def test_row_scope(self):
        cells = {"gravity/a": ("PASS", None, None), "gravity/b": ("FAIL", None, None), "gravity/c": ("ABSTAIN", None, "todo: the strong field"),
                 "atomic/a": ("ABSTAIN", None, "not my business"), "quantum/a": ("ABSTAIN", None, "observable not implemented")}
        report = scope.row_scope(["gravity", "atomic"], cells, COUNTED, uncounted=["gravity/old"], slots=["atomic/slot"],
                                 planned={"gravity": 3, "optics": 2}, own=lambda eval_id: eval_id == "gravity/a")
        self.assertEqual(report["claimed"], ["atomic", "gravity"])
        self.assertEqual(report["packs"]["gravity"], {"evals": 3, "firm": 1, "own_firm": 1, "rest": 0, "fail": 1, "todo": 1, "gap": 0,
                                                      "unrun": 0, "uncounted": 1, "planned": 3})
        # atomic is claimed: the abstention is an owned gap, and atomic/b, with no result at all, was not run here
        self.assertEqual((report["packs"]["atomic"]["gap"], report["packs"]["atomic"]["unrun"], report["packs"]["atomic"]["uncounted"]), (1, 1, 1))
        self.assertEqual(report["out"], 1)                                               # quantum/a: neutral
        self.assertEqual(report["states"]["quantum/a"], "out")
        self.assertAlmostEqual(report["pass_share"], 1 / 5)
        self.assertAlmostEqual(report["owned_fail_share"], 3 / 5)                        # FAIL + TODO + gap
        self.assertAlmostEqual(report["unfinished_share"], 3 / 5)                        # TODO + gap + not run
        self.assertEqual(scope.row_scope([], {}, COUNTED)["pass_share"], None)          # claims nothing: no share at all

    def test_planned_file(self):
        folder = Path(tempfile.mkdtemp(prefix="pe-planned-"))
        try:
            self.assertEqual(scope.planned_by_pack(folder / "missing.yaml"), {})
            (folder / "list.yaml").write_text(yaml.safe_dump([{"id": "quantum/double-slit"}, {"id": "quantum/delayed-choice"},
                                                              {"id": "optics/snell"}, {"question": "no id"}]))
            self.assertEqual(scope.planned_by_pack(folder / "list.yaml"), {"quantum": 2, "optics": 1})
            (folder / "dict.yaml").write_text(yaml.safe_dump({"evals": [{"id": "gravity/x"}]}))
            self.assertEqual(scope.planned_by_pack(folder / "dict.yaml"), {"gravity": 1})
            (folder / "bad.yaml").write_text("{: [")
            self.assertEqual(scope.planned_by_pack(folder / "bad.yaml"), {})
        finally:
            shutil.rmtree(folder, ignore_errors=True)


def result(theory, eval_id, verdict, value=1.0, reason=None, flags=()):
    bits = 13.5
    matched = bits if verdict == "PASS" else 0.3 * bits if verdict != "ABSTAIN" else 0.0
    per_case = [{"id": "case", "status": "abstain", "reason": reason}] if verdict == "ABSTAIN" else []
    return {"theory": theory, "eval": eval_id, "observable": "test.observable", "flags": list(flags), "answers": {"case": {"y": [value]}},
            "probes": {}, "theory_seconds": 0.01, "sandboxed": True,
            "score": {"all": {"verdict": verdict, "marginal": None, "closeness": matched / bits, "chi2": 0.5 if verdict == "PASS" else 400.0,
                              "chi2_per_dof": 0.5, "dof": 1, "n": 1, "answered": 0 if verdict == "ABSTAIN" else 1, "cases": 1,
                              "available_bits": bits, "matched_bits": matched, "sigma": 0.7, "z": [0.7 * value], "median_case_chi2_per_n": 0.5},
                      "per_case": per_case}}


class Board(unittest.TestCase):
    """The scoreboard and the page built from results written by hand (the evals of the repository: three in gravity,
    two in atomic).  'gr' is blessed and claims gravity; 'cosmo' extends it and repeats its answers; 'narrow' claims one
    pack and passes it; 'broad' claims two and fails much; 'todo-row' acknowledges its failures; 'quiet' declares no
    scope and answers one atomic eval."""
    GRAVITY = ["gravity/mercury-perihelion", "gravity/solar-light-deflection", "gravity/cassini-shapiro-delay"]
    ATOMIC = ["atomic/hydrogen-levels", "atomic/helium-ionization"]

    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="pe-scope-"))
        cls.saved = (paths.THEORIES, paths.RESULTS, paths.SCOREBOARD)
        paths.THEORIES, paths.RESULTS, paths.SCOREBOARD = cls.tmp / "theories", cls.tmp / "results", cls.tmp / "scoreboard"
        rows = {"gr": {"tags": ["blessed"], "kind": "established", "scope": ["gravity"]},
                "cosmo": {"tags": ["blessed"], "kind": "established", "scope": [], "extends": "gr"},
                "narrow": {"tags": ["fringe"], "kind": "alternative", "scope": ["gravity"]},
                "broad": {"tags": ["fringe"], "kind": "alternative", "scope": ["gravity", "atomic"]},
                "todo-row": {"tags": ["fringe"], "kind": "continuum", "scope": ["gravity", "atomic"]},
                "quiet": {"tags": ["research"], "kind": "alternative", "scope": []}}
        for name, extra in rows.items():
            (paths.THEORIES / name).mkdir(parents=True)
            manifest = dict({"name": name, "version": "1", "summary": f"the row {name}", "command": ["true"]}, **extra)
            (paths.THEORIES / name / "theory.yaml").write_text(yaml.safe_dump(manifest), encoding="utf-8")
        g, a = cls.GRAVITY, cls.ATOMIC
        cells = [result("gr", eval_id, "PASS", 1.0 + index) for index, eval_id in enumerate(g)]
        cells += [result("cosmo", g[0], "PASS", 1.0)]                                     # the same answer as its parent's
        cells += [result("narrow", eval_id, "PASS", 5.0 + index) for index, eval_id in enumerate(g)]
        cells += [result("narrow", eval_id, "ABSTAIN", reason="atoms are not this theory's business") for eval_id in a]
        cells += [result("broad", g[0], "PASS", 9.0), result("broad", g[1], "FAIL", 9.0), result("broad", g[2], "FAIL", 9.0),
                  result("broad", a[0], "FAIL", 9.0), result("broad", a[1], "ABSTAIN", reason="observable not implemented by this theory")]
        cells += [result("todo-row", g[0], "PASS", 7.0)]
        cells += [result("todo-row", eval_id, "ABSTAIN", reason="todo: a formula from the medium") for eval_id in g[1:] + a]
        cells += [result("quiet", a[0], "PASS", 11.0)]
        for cell in cells:
            path = paths.RESULTS / cell["theory"] / (cell["eval"].replace("/", "__") + ".json")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(cell), encoding="utf-8")
        cls.board = scoreboard.build()
        cls.rows = {row["theory"]: row for row in cls.board["theories"]}
        cls.page = html.render(json.loads(json.dumps(scoreboard._strict(cls.board))))

    @classmethod
    def tearDownClass(cls):
        paths.THEORIES, paths.RESULTS, paths.SCOREBOARD = cls.saved
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def totals(self, name):
        return self.rows[name]["in_scope"]["totals"]

    def state(self, name, eval_id):
        return self.board["cells"][f"{name}::{eval_id}"]["scope_state"]

    def test_owned_gap_todo_and_neutral(self):
        self.assertEqual(self.state("broad", self.ATOMIC[1]), "gap")                     # claimed, no answer
        self.assertEqual(self.state("todo-row", self.ATOMIC[0]), "todo")
        self.assertEqual(self.state("narrow", self.ATOMIC[0]), "out")                    # not claimed: neutral
        self.assertEqual(self.totals("narrow")["evals"], 3)
        self.assertEqual(self.rows["narrow"]["in_scope"]["out"], 2)
        t = self.totals("todo-row")
        self.assertEqual((t["firm"], t["todo"], t["gap"], t["fail"]), (1, 4, 0, 0))

    def test_answering_claims_the_pack_for_a_row_without_scope(self):
        self.assertEqual(self.rows["quiet"]["in_scope"]["claimed"], ["atomic"])
        self.assertEqual(self.rows["quiet"]["in_scope"]["by_answer"], ["atomic"])
        self.assertEqual(self.totals("quiet")["evals"], 2)
        self.assertEqual(self.totals("quiet")["unrun"], 1)                               # no result for helium

    def test_a_repeat_by_a_descendant_does_not_take_the_parents_pass(self):
        # cosmo extends gr and gives gr's number on Mercury: the pass is gr's own, not cosmo's
        self.assertEqual(self.totals("gr")["own_firm"], 3)
        self.assertEqual(self.totals("cosmo")["firm"], 1)
        self.assertEqual(self.totals("cosmo")["own_firm"], 0)

    def test_narrow_and_good_beats_broad_and_wrong(self):
        narrow, broad = self.rows["narrow"]["in_scope"], self.rows["broad"]["in_scope"]
        self.assertEqual(narrow["pass_share"], 1.0)
        self.assertAlmostEqual(broad["pass_share"], 1 / 5)
        self.assertAlmostEqual(broad["fail_share"], 3 / 5)
        self.assertAlmostEqual(self.rows["todo-row"]["in_scope"]["fail_share"], 0.0)  # unfinished, not wrong
        self.assertAlmostEqual(self.rows["todo-row"]["in_scope"]["owned_fail_share"], 4 / 5)

    def test_the_page(self):
        board = self.page.split('<table class="board"', 1)[1]
        self.assertIn("TODO: in a pack it claims", board)
        self.assertIn("OWNED GAP: in a pack it claims", board)
        self.assertIn("OUT OF SCOPE: not in the packs it claims; neutral", board)
        self.assertIn('<h2>The chart: each theory within its own scope</h2>', self.page)
        self.assertIn('class="sbars"', self.page)
        bars = self.page.split('class="sbars"', 1)[1].split("</div></div>", 0)[0]
        self.assertIn("1</b>/5 firm (20%) · <span class=\"ws\">3 fail</span> · 1 gap", bars)    # broad
        self.assertIn("1</b>/5 firm (20%) · 0 fail · 4 TODO", bars)                         # todo-row

    def test_chart_data(self):
        board = json.loads(json.dumps(scoreboard._strict(self.board)))
        rows = html.ordered_theories(board)
        by_name = {row["theory"]: row for row in rows}
        self.assertEqual(html.scope_counts(board, by_name["narrow"])["own"] + html.scope_counts(board, by_name["narrow"])["firm"], 3)
        # The frontier is drawn among rows with MIN_SCOPE or more counted evals in scope: 'narrow' (3/3) is not a candidate.
        edge = [row["theory"] for row in html.scope_frontier(board, rows)]
        self.assertTrue(edge)
        self.assertNotIn("narrow", edge)
        self.assertTrue(all(html.scope_counts(board, by_name[name])["evals"] >= html.MIN_SCOPE for name in edge))
        svg, _ = html.scope_svg(board, rows, "pass")

        def ring_y(name):
            tip = svg.split(f"<title>{name} (", 1)[1]
            return float(tip.split('cy="', 1)[1].split('"', 1)[0])

        self.assertLess(ring_y("narrow"), ring_y("broad"))                               # higher on the page is better
        svg_fail, _ = html.scope_svg(board, rows, "fail")
        top = float(svg_fail.split("<title>todo-row (", 1)[1].split('cy="', 1)[1].split('"', 1)[0])
        low = float(svg_fail.split("<title>broad (", 1)[1].split('cy="', 1)[1].split('"', 1)[0])
        self.assertLess(top, low)                                                        # unfinished is not drawn as wrong


class Fallback(unittest.TestCase):
    def test_a_board_without_in_scope_is_read_from_its_cells(self):
        from tests.test_html import tiny_board
        board = tiny_board()
        rows = {row["theory"]: row for row in board["theories"]}
        report = html.in_scope(board, rows["lean-rival"])                                 # no scope: answered gravity only
        self.assertEqual(report["claimed"], ["gravity"])
        self.assertEqual(report["totals"]["evals"], 1)
        self.assertEqual(html.classify({"verdict": "ABSTAIN", "reason": "todo: soon"}, True), "d")
        self.assertEqual(html.classify({"verdict": "ABSTAIN", "reason": "no"}, True), "g")
        self.assertEqual(html.classify(None, True), "n")
        self.assertEqual(html.classify({"verdict": "ABSTAIN", "reason": "todo: soon"}, False), "o")


if __name__ == "__main__":
    unittest.main()
