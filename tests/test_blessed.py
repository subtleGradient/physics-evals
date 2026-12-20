"""The board read against the blessed set (harness/scoreboard.py), with no status-quo row anywhere.

Three real evals, results written by hand, four rows in a theories folder of their own: two tagged blessed ('gr', 'qm'),
a rival and a fixture.  The rules under test (README, 'The board'):
  - an answer identical to the answer of any blessed row is not a row's own; for a blessed row, any OTHER blessed row;
  - 'better / same / worse' is against the best strict verdict among the (other) blessed rows that answer the eval;
  - a firm pass adds to the consensus only where no blessed row other than the row itself passes firmly;
  - the blessed column gives, per eval, the best strict verdict among the blessed rows and names the row; it is not a row,
    not ranked, not on the chart, not in the badges."""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from harness import html, ledger, paths, scoreboard  # noqa: E402

MERCURY, DEFLECTION, HYDROGEN = "gravity/mercury-perihelion", "gravity/solar-light-deflection", "atomic/hydrogen-levels"


def result(theory, eval_id, verdict, value, chi2, z):
    bits = 13.5
    matched = bits if verdict == "PASS" else 0.3 * bits
    return {"theory": theory, "eval": eval_id, "observable": "test.observable", "flags": [], "answers": {"case": {"y": [value]}},
            "probes": {}, "theory_seconds": 0.01, "sandboxed": True,
            "score": {"all": {"verdict": verdict, "marginal": None, "closeness": matched / bits, "chi2": chi2, "chi2_per_dof": chi2, "dof": 1,
                              "n": 1, "answered": 1, "cases": 1, "available_bits": bits, "matched_bits": matched, "sigma": abs(z[0]),
                              "z": z, "median_case_chi2_per_n": chi2}}}


class BlessedSet(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="pe-blessed-"))
        cls.saved = (paths.THEORIES, paths.RESULTS, paths.SCOREBOARD)
        paths.THEORIES, paths.RESULTS, paths.SCOREBOARD = cls.tmp / "theories", cls.tmp / "results", cls.tmp / "scoreboard"
        rows = {"gr": {"tags": ["blessed", "domain:gravity"], "kind": "established"},
                "qm": {"tags": ["blessed", "domain:atomic"], "kind": "established"},
                "rival": {"tags": ["fringe"], "kind": "alternative"},
                "_noise": {"tags": ["fixture"], "kind": "fixture"}}
        for name, extra in rows.items():
            (paths.THEORIES / name).mkdir(parents=True)
            manifest = dict({"name": name, "version": "1", "summary": f"the row {name}", "command": ["true"]}, **extra)
            (paths.THEORIES / name / "theory.yaml").write_text(yaml.safe_dump(manifest), encoding="utf-8")
        cells = [
            # Mercury: only gr among the blessed rows answers; the rival gives the same numbers.
            result("gr", MERCURY, "PASS", 1.0, 0.02, [0.14]), result("rival", MERCURY, "PASS", 1.0, 0.02, [0.14]),
            # Deflection: both blessed rows give the same answer; the rival a different one that also passes.
            result("gr", DEFLECTION, "PASS", 2.0, 0.8, [0.9]), result("qm", DEFLECTION, "PASS", 2.0, 0.8, [0.9]),
            result("rival", DEFLECTION, "PASS", 2.5, 1.5, [1.2]),
            # Hydrogen: qm fails, gr is silent, the rival passes where no blessed row does.
            result("qm", HYDROGEN, "FAIL", 3.0, 400.0, [20.0]), result("rival", HYDROGEN, "PASS", 3.3, 0.5, [0.7]),
            result("_noise", HYDROGEN, "FAIL", 9.0, 900.0, [30.0]),
        ]
        for cell in cells:
            path = paths.RESULTS / cell["theory"] / (cell["eval"].replace("/", "__") + ".json")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(cell), encoding="utf-8")
        cls.board = scoreboard.build()
        cls.rows = {row["theory"]: row for row in cls.board["theories"]}

    @classmethod
    def tearDownClass(cls):
        paths.THEORIES, paths.RESULTS, paths.SCOREBOARD = cls.saved
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def versus(self, name):
        return self.rows[name]["versus_blessed"]

    def cell(self, name, eval_id):
        return self.board["cells"][f"{name}::{eval_id}"]

    def test_there_is_no_reference_row(self):
        self.assertNotIn("reference", self.board)
        self.assertEqual(self.board["blessed"], ["gr", "qm"])
        self.assertTrue(self.rows["gr"]["blessed"] and self.rows["qm"]["blessed"])
        self.assertFalse(self.rows["rival"]["blessed"])
        self.assertEqual([row["theory"] for row in self.board["theories"]][:2], ["gr", "qm"])      # the blessed rows first

    def test_identical_to_any_blessed_row_is_not_its_own(self):
        self.assertEqual(self.cell("rival", MERCURY)["versus_blessed"], "identical")
        self.assertEqual(self.cell("rival", MERCURY)["not_its_own"], ["= gr"])
        self.assertEqual(self.cell("rival", MERCURY)["blessed_row"], "gr")

    def test_a_blessed_row_is_read_against_the_other_blessed_rows(self):
        # gr is alone on Mercury: its own.  On the deflection gr and qm give the same answer: neither's own.
        self.assertEqual(self.cell("gr", MERCURY)["versus_blessed"], "blessed_silent")
        self.assertIsNone(self.cell("gr", MERCURY)["not_its_own"])
        self.assertEqual(self.cell("gr", DEFLECTION)["not_its_own"], ["= qm"])
        self.assertEqual(self.cell("qm", DEFLECTION)["not_its_own"], ["= gr"])
        self.assertEqual({key: self.versus("gr")[key] for key in ("answers", "identical", "blessed_silent", "distinct_firm_pass")},
                         {"answers": 2, "identical": 1, "blessed_silent": 1, "distinct_firm_pass": 1})
        self.assertEqual({key: self.versus("qm")[key] for key in ("answers", "identical", "blessed_silent", "distinct_firm_pass")},
                         {"answers": 2, "identical": 1, "blessed_silent": 1, "distinct_firm_pass": 0})   # its own answer fails

    def test_better_same_worse_is_against_the_best_blessed_verdict(self):
        self.assertEqual(self.cell("rival", DEFLECTION)["versus_blessed"], "same")     # differs, and some blessed row passes too
        self.assertEqual(self.cell("rival", HYDROGEN)["versus_blessed"], "better")     # passes where the blessed rows fail
        self.assertEqual(self.cell("rival", HYDROGEN)["blessed_row"], "qm")
        self.assertEqual({key: self.versus("rival")[key] for key in ("answers", "identical", "better", "same", "worse", "distinct_firm_pass")},
                         {"answers": 3, "identical": 1, "better": 1, "same": 1, "worse": 0, "distinct_firm_pass": 1})
        self.assertEqual(self.cell("_noise", HYDROGEN)["versus_blessed"], "same")             # a fail against a fail

    def test_the_blessed_column(self):
        column = self.board["blessed_cells"]
        self.assertEqual((column[MERCURY]["theory"], column[MERCURY]["verdict"], column[MERCURY]["firm"]), ("gr", "PASS", ["gr"]))
        self.assertEqual(column[DEFLECTION]["verdict"], "PASS")
        self.assertEqual(sorted(column[DEFLECTION]["firm"]), ["gr", "qm"])
        self.assertEqual((column[HYDROGEN]["theory"], column[HYDROGEN]["verdict"]), ("qm", "FAIL"))
        # Not a row: no badge, no point on the chart, no line of the tables.
        self.assertNotIn("blessed", [badge["theory"] for badge in self.board["badges"]])
        page = html.render(self.board)
        self.assertNotIn("best of", page.split("<svg", 1)[1].split("</svg>", 1)[0])
        self.assertIn('<td class="p bl" title="blessed · gravity/mercury-perihelion&#10;PASS, from gr', page)
        text = (paths.SCOREBOARD / "SCOREBOARD.md").read_text(encoding="utf-8")
        self.assertIn("| eval | blessed (best) |", text)
        self.assertNotIn("status quo", text)

    def test_badges_take_no_reference_argument(self):
        self.assertEqual(ledger.badges(self.board["theories"]), self.board["badges"])


if __name__ == "__main__":
    unittest.main()
