"""The page in the repository root.  Run:  python3 -m unittest tests.test_html"""
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from harness import html  # noqa: E402


def pack(closeness, passes, answered, evals, **more):
    return dict({"closeness": closeness, "PASS": passes, "answered": answered, "evals": evals, "marginal": 0}, **more)


def theory(name, kind, breadth, knob_bits, packs, **versus):
    return {"theory": name, "kind": kind, "summary": f"the summary of {name} <with> markup", "breadth": breadth, "knob_bits": knob_bits,
            "runtime_fit_bits": 0.0, "packs": packs, "counted_PASS": sum(entry["PASS"] for entry in packs.values()),
            "versus_reference": dict({"answers": 0, "identical": 0, "better": 0, "same": 0, "worse": 0}, **versus)}


def cell(verdict, closeness=0.5, **more):
    return dict({"verdict": verdict, "marginal": None, "closeness": closeness, "chi2_per_dof": 1.2, "sigma": 0.7, "n": 2, "flags": [],
                 "versus_reference": None}, **more)


def tiny_board():
    """Two packs and three evals; a status quo that answers everything, a rival that knows only gravity, and the usual fixtures.
    A board as it was written before this session: no description length, no sectors, no eras, no stances."""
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
            "lean-rival::atomic/hydrogen": cell("ABSTAIN", 0.0, n=0, sigma=None, chi2_per_dof=None, reason="atoms are not gravity"),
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


def table(page, name):
    return page.split(f'id="{name}"', 1)[1].split("</table>", 1)[0]


def line_of(text, name):
    return next(line for line in text.splitlines() if f"</span>{name}<" in line)


class Page(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with tempfile.TemporaryDirectory() as folder:
            path = html.write_index(tiny_board(), Path(folder) / "index.html")
            cls.page = path.read_text(encoding="utf-8")
        cls.board = table(cls.page, "board")
        cls.summary = table(cls.page, "summary")
        cls.packs = table(cls.page, "packs")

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
        self.assertRegex(self.page, r"table\.summary th\.name\{position:sticky;left:0")     # the names stay when a wide table scrolls sideways

    def test_out_of_scope_is_never_blank(self):
        # An abstention and a missing cell are both drawn as out of scope, and say so.
        hydrogen, again = self.row("hydrogen"), self.row("mercury-again<small>not counted</small>")
        self.assertIn('<td class="nh o" title="lean-rival · atomic/hydrogen', hydrogen)
        self.assertIn("OUT OF SCOPE: the theory declines to answer", hydrogen)
        self.assertIn("in its own words: atoms are not gravity", hydrogen)
        self.assertIn("OUT OF SCOPE: no answer on record", again)
        self.assertNotIn("<td></td>", self.page)
        self.assertNotIn('<td class=""></td>', self.page)
        # In the table of packs the rival's atomic pack is out of scope, in words.
        rival = line_of(self.packs, "lean-rival")
        self.assertIn('class="pk o"', rival)
        self.assertIn("out of scope", rival)

    def test_verdict_classes(self):
        mercury = self.row("mercury")
        self.assertEqual(html.classify(None), "o")
        self.assertEqual(html.classify({"verdict": "ABSTAIN"}), "o")
        self.assertEqual(html.classify({"verdict": "PASS", "marginal": True}), "m")
        self.assertIn('<td class="p"', mercury)                  # the status quo passes firmly
        self.assertIn('<td class="nh p s c" title="lean-rival', mercury)   # the rival's identical answer carries the '=' badge
        self.assertIn("CARRIES THE ANSWER", mercury)               # and the answer scan's finding is marked and spelled out
        self.assertIn("43.1 in theory.py", mercury)
        self.assertIn("✓<small><i>=</i>100</small>", mercury)     # the sign is the verdict; the small number is the closeness
        self.assertIn('<td class="nh f"', mercury)
        self.assertIn('<td class="r"', mercury)                  # _noise, partial
        self.assertIn("✗<small>80</small>", self.row("hydrogen"))    # a fail that is 80% close: the sign follows the colour, not the closeness
        self.assertIn("20.0 sigma", self.row("hydrogen"))          # the sigma is in the tooltip
        self.assertIn('class="ev unc pk-gravity"', self.row("mercury-again<small>not counted</small>"))

    def test_switches_need_no_script(self):
        # Theories outside the short list are hidden by a checkbox; the status quo and the fixtures stay.
        self.assertIn('<td class="nh f" title="told-more-knows-less', self.row("mercury"))
        self.assertIn('<td class="nh p s c" title="lean-rival', self.row("mercury"))
        self.assertIn('<td class="p" title="status-quo', self.row("mercury"))
        self.assertIn('<td class="r" title="_noise', self.row("mercury"))
        self.assertIn("#headline-only:checked ~ table .nh{display:none!important}", self.page)
        self.assertIn("#counted-only:checked ~ table tr.unc{display:none!important}", self.page)
        self.assertIn("#by-era:checked ~ table.board tbody{display:flex;flex-direction:column}", self.page)
        for switch in ("headline-only", "counted-only", "by-era"):
            self.assertLess(self.page.index(f'id="{switch}"'), self.page.index('<table class="board"'))

    def test_columns(self):
        head = self.board.split("</thead>", 1)[0]
        names = [part.split("</div>")[0].split("<div>")[1] for part in head.split('<th class="th')[1:]]
        self.assertEqual(names, ["status-quo", "lean-rival", "told-more-knows-less", "_oracle", "_noise"])   # reference first, fixtures last, no cheat
        self.assertNotIn("_cheat_table", self.page)
        self.assertIn("&lt;with&gt; markup", self.page)          # text from manifests is escaped

    def test_an_old_board_is_still_drawn(self):
        # No description length: the chart falls back on the bits told.  No 'counts_as' and no 'own_code': what a pass counts as
        # is read from the flags (a borrowed answer from its 'borrows:' flag).
        board = tiny_board()
        tally = html.tallies(board)
        self.assertEqual((tally["status-quo"]["N"], tally["lean-rival"]["N"], tally["lean-rival"]["borrowed"], tally["lean-rival"]["any"]), (1, 0, 1, 1))
        rows = html.ordered_theories(board, tally)
        own = lambda row: float(tally[row["theory"]]["N"])       # noqa: E731
        self.assertEqual([row["theory"] for row in html.frontier(rows, own, "status-quo")], ["status-quo"])
        self.assertIn("<svg", self.page)
        self.assertIn("Frontier (no theory is both shorter and passes more): status-quo.", self.page)
        self.assertNotIn('id="stances"', self.page)                # nobody states a stance: no empty table

    def test_shown_but_not_counted_is_tallied_apart(self):
        # gravity/mercury-again is shown, not counted: the status quo answers it (a marginal pass, so no firm pass).
        quo = line_of(self.packs, "status-quo")
        self.assertIn('<small class="nc">not counted: 0 of 1 pass</small>', quo)
        self.assertIn('<b>1</b><span class="of">/1</span><span class="stk"><i class="sg" style="width:100.0%"></i></span><small>closeness 100%</small>', quo)
        self.assertNotIn('class="nc"', line_of(self.packs, "lean-rival"))      # it answers none of them: nothing to tally

    def test_screenshot_finds_its_sections_by_name(self):
        self.assertLess(html._heading(self.page, "h-charts"), html._heading(self.page, "h-packs"))
        self.assertLess(html._heading(self.page, "h-packs"), html._heading(self.page, "h-board"))
        self.assertIsNone(html._heading(self.page, "h-nowhere"))


def board_with_distinct():
    """The same board as the harness writes it now: description lengths, sectors, eras, own code, selected passes, stances,
    what each theory says that the status quo does not, a part of the status quo, a pack of previews, an answer borrowed
    from a third theory, the union fixture, and a row built here that imports nearly everything."""
    board = tiny_board()
    rows = {row["theory"]: row for row in board["theories"]}
    board["sectors"], board["eras"] = ["gravitation", "quantum"], ["newton", "einstein"]
    board["evals"][0]["era"], board["evals"][1]["era"], board["evals"][2]["era"] = "einstein", "newton", "newton"
    rows["lean-rival"]["distinct_breadth"] = 0.0                     # its one answer is the status quo's
    rows["lean-rival"]["versus_reference"].update(distinct_firm_pass=0, own_code_firm_pass=0)
    rows["lean-rival"].update(description_bits=30000.0, metadata={"own_code_bits": 2000.0, "borrowed_code_bits": 27000.0}, sector_mean=0.5, sector_mean_own=0.0,
                              sectors={"gravitation": {"closeness": 1.0, "answered": 1}, "quantum": {"closeness": 0.0, "answered": 0}},
                              stances={"faster_than_light_signals": {"value": "allowed", "because": "its source says so on p. 3"}, "spacetime_dimensions": 11},
                              invokes=[{"what": "a medium", "share_of_cosmic_energy": 0.95, "note": "the whole dark sector"},
                                       {"what": "seven extra dimensions", "share_of_cosmic_energy": None}], unseen_share=0.95,
                              sharing={"sectors": ["gravitation"], "executed_bytes": 420, "shared_bytes": 0, "shared_core": None, "imported_share": 0.9})
    board["cells"]["lean-rival::gravity/mercury"]["own_code"] = False
    rows["told-more-knows-less"]["distinct_breadth"] = 0.2
    rows["told-more-knows-less"]["versus_reference"].update(distinct_firm_pass=0, own_code_firm_pass=0)
    rows["told-more-knows-less"].update(description_bits=9000.0, invokes=[], unseen_share=0.0, flags=["reads-own-text"],
                                        stances={"faster_than_light_signals": "forbidden", "spacetime_dimensions": "3 space + time"})
    rows["status-quo"].update(distinct_breadth=0.9, description_bits=200000.0, sector_breadth=0.9, counted_PASS=2, counted_PASS_selected=1,
                              metadata={"own_code_bits": 190000.0, "borrowed_code_bits": 0.0},
                              sectors={"gravitation": {"closeness": 1.0, "answered": 1}, "quantum": {"closeness": 0.8, "answered": 1}},
                              sharing={"sectors": ["gravitation", "quantum"], "executed_bytes": 12622, "shared_bytes": 1262, "shared_core": 0.1, "imported_share": 0.0})
    rows["status-quo"]["versus_reference"].update(own_code_firm_pass=2)
    rows["status-quo"]["packs"]["atomic"].update(PASS=1, PASS_selected=1)
    board["cells"]["status-quo::atomic/hydrogen"] = cell("PASS", 1.0, flags=["selected"], own_code=True)   # its author knew this answer
    board["cells"]["status-quo::gravity/mercury"]["own_code"] = True
    board["theories"].append(theory("general-relativity", "status-quo-part", 0.5, 0.0, {"atomic": pack(0.0, 0, 0, 1), "gravity": pack(1.0, 1, 1, 1)},
                                    answers=1, identical=1, distinct_firm_pass=0, own_code_firm_pass=1))
    board["theories"][-1].update(distinct_breadth=0.0, description_bits=20000.0)
    board["cells"]["general-relativity::gravity/mercury"] = cell("PASS", 1.0, versus_reference="identical", flags=["borrows:status-quo"], own_code=True)
    board["theories"].append(theory("_patchwork", "fixture", 0.7, 3.0, {"atomic": pack(0.4, 0, 1, 1), "gravity": pack(1.0, 1, 1, 1)}, answers=2))
    board["theories"][-1]["description_bits"] = 50000.0
    board["evals"].append({"id": "matter/sound", "title": "Speed of sound in water", "counts": False, "era": "newton"})
    board["cells"]["status-quo::matter/sound"] = cell("PASS", 0.99)
    board["cells"]["told-more-knows-less::atomic/hydrogen"]["not_its_own"] = ["= bohr", "same calculation as bohr (declared)"]
    board["cells"]["told-more-knows-less::gravity/mercury"]["flags"] = ["changed-after-data"]
    return board


class PageWithDistinct(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = board_with_distinct()
        cls.page = html.render(cls.data)
        cls.tally = html.tallies(cls.data)
        cls.board = table(cls.page, "board")
        cls.summary = table(cls.page, "summary")
        cls.packs = table(cls.page, "packs")

    def test_order_never_flatters_by_position(self):
        # The status quo, its parts, rows with a firm pass of their own that the status quo lacks, the other theories by the
        # firm passes of their own code (then closeness), rows built here, then the fixtures with the patchwork first.
        names = [row["theory"] for row in html.ordered_theories(self.data)]
        self.assertEqual(names, ["status-quo", "general-relativity", "lean-rival", "told-more-knows-less", "_patchwork", "_oracle", "_noise"])
        built = dict(self.data, theories=[dict(row, built_here=row["theory"] == "lean-rival") for row in self.data["theories"]])
        names = [row["theory"] for row in html.ordered_theories(built)]
        self.assertLess(names.index("told-more-knows-less"), names.index("lean-rival"))
        # A firm pass the status quo lacks does not lift a row built here above the published rows.
        for row in built["theories"]:
            if row["theory"] == "lean-rival":
                row["versus_reference"] = dict(row["versus_reference"], distinct_firm_pass=1)
        names = [row["theory"] for row in html.ordered_theories(built)]
        self.assertLess(names.index("told-more-knows-less"), names.index("lean-rival"))

    def test_engineering_codes_stand_in_their_own_block(self):
        # Off-the-shelf codes: below the rows built here, above the fixtures, under a line that says what they are; never on a
        # frontier and never a candidate for a badge.
        board = board_with_distinct()
        board["theories"].append(theory("lib-orbits", "engineering", 0.5, 0.0, {"atomic": pack(0.0, 0, 0, 1), "gravity": pack(1.0, 1, 1, 1)},
                                        answers=1, distinct_firm_pass=1, own_code_firm_pass=1))
        board["theories"][-1].update(description_bits=100.0)
        board["cells"]["lib-orbits::gravity/mercury"] = cell("PASS", 1.0, versus_reference="better", own_code=True)
        tally = html.tallies(board)
        rows = html.ordered_theories(board, tally)
        names = [row["theory"] for row in rows]
        self.assertEqual(names[-4:], ["lib-orbits", "_patchwork", "_oracle", "_noise"])
        self.assertNotIn("lib-orbits", [row["theory"] for row in html.frontier(rows, lambda row: html.elegance(row, tally, "status-quo"), "status-quo")])
        page = html.render(board)
        summary = table(page, "summary")
        self.assertLess(summary.index("Off-the-shelf codes run as they ship: what you can already compute, not a theory"), summary.index("</span>lib-orbits<"))
        self.assertLess(summary.index("</span>lib-orbits<"), summary.index("Fixtures: calibrations, not theories"))
        self.assertIn("4 theories, 1 engineering codes and 3 fixtures", page)
        # A code a thousand times longer than any theory does not stretch the scale: it is drawn at the right edge, marked.
        board["theories"][-1].update(description_bits=9e9)
        wide = html.render(board)
        self.assertNotIn(">10,000,000</text>", wide)
        # Level with the frontier it would sit on the frontier line: it is not drawn as a point but named at the top edge, with its number.
        self.assertIn("lib-orbits, an off-the-shelf code: 1<title>", wide)
        self.assertNotIn(">»</text>", wide)
        board["theories"][-1]["versus_reference"].update(own_code_firm_pass=0, distinct_firm_pass=0)
        board["cells"]["lib-orbits::gravity/mercury"] = cell("FAIL", 0.0, versus_reference="worse", own_code=True)
        self.assertIn(">»</text>", html.render(board))
        for title, who, rule in html.badges(board, rows, tally):
            self.assertNotIn("lib-orbits", who + rule)

    def test_blocks_are_named(self):
        lines = [line for line in self.summary.splitlines() if line.startswith('<tr class="blk">')]
        self.assertEqual(len(lines), 3)                            # the status quo and its parts; the other theories; fixtures
        self.assertIn("The status quo and its parts", lines[0])
        self.assertIn("one collaborator&#39;s manuscripts", lines[1])
        self.assertIn("Fixtures: calibrations, not theories", lines[2])
        self.assertIn("row.className.indexOf('blk')===0", self.page)      # sorting a table drops the lines of the blocks

    def test_rows_with_no_pass_of_their_own_are_folded(self):
        # A wall of rows that pass nothing by their own code hides the few that do: per block such rows are folded behind one
        # line that counts them, opened by a checkbox (no script), and nothing is left out of the page.
        board = board_with_distinct()
        for index in range(4):
            board["theories"].append(theory(f"quiet-{index}", "historical", 0.0, 0.0, {"atomic": pack(0.0, 0, 0, 1), "gravity": pack(0.0, 0, 0, 1)},
                                            distinct_firm_pass=0, own_code_firm_pass=0))
        page = html.render(board)
        tally = html.tallies(board)
        plan = html.arranged(html.ordered_theories(board, tally), tally, "status-quo")
        self.assertEqual([(row["theory"], block) for row, block in plan if block is not None],
                         [("lean-rival", 3), ("quiet-0", 3), ("quiet-1", 3), ("quiet-2", 3), ("quiet-3", 3), ("told-more-knows-less", 3)])
        for name in ("summary", "packs"):
            body = table(page, name)
            self.assertIn(f'<label for="open-{name}-3">6 theories with no pass of their own <span class="shut">(open)</span>', body)
            self.assertIn("1 of them shows firm passes that are not its own: known beforehand, a constant, identical to the status quo&#39;s, borrowed or looked up (the most: lean-rival 1).", body)
            self.assertEqual(body.count(f'z z-{name}-3">'), 6)
            self.assertIn(f'<tr class="k-historical z z-{name}-3"><th class="name"', line_of(body, "quiet-2"))
            self.assertNotIn(" z ", line_of(body, "status-quo"))
            self.assertLess(page.index(f'<input type="checkbox" class="fold" id="open-{name}-3"'), page.index(f'id="{name}"'))
            self.assertIn(f"#open-{name}-3:checked ~ table tr.z-{name}-3{{display:table-row}}", page)
        self.assertIn("table.summary tr.z{display:none}", page)
        self.assertNotIn('class="blk fold"', self.page)             # two such rows are not worth a fold

    def test_a_row_that_mostly_imports_is_marked(self):
        # lean-rival: 90% of what it ran is imported, and it borrows files.  The mark stands after its name, in the colour of the
        # imported part of the bar.  The rule: the imported share as printed (borrowed files, plus its own lines that ran only for
        # another row's answers) above one half, for a row that borrows at least some code from another row.
        rows = {row["theory"]: row for row in self.data["theories"]}
        self.assertTrue(html.mostly_imported(rows["lean-rival"], "status-quo"))
        self.assertFalse(html.mostly_imported(rows["told-more-knows-less"], "status-quo"))
        self.assertFalse(html.mostly_imported(dict(rows["lean-rival"], kind="status-quo-part"), "status-quo"))    # a part's code is the status quo's by construction
        self.assertTrue(html.mostly_imported({"theory": "x", "description_bits": 100.0, "metadata": {"borrowed_code_bits": 60.0}}))   # no trace: by description length
        # A trace that saw only imported lines, of a row that has passes of its own which differ from the status quo's, missed the
        # row's own lines: the description length decides.
        traced = {"theory": "x", "description_bits": 100.0, "metadata": {"borrowed_code_bits": 26.0}, "sharing": {"imported_share": 1.0, "borrowed_share": 1.0, "retyped_share": 0.0}}
        self.assertTrue(html.mostly_imported(traced))
        self.assertFalse(html.mostly_imported(traced, own_new=4))
        self.assertEqual(html.imported_share(traced), (1.0, "trace"))
        self.assertEqual(html.imported_share(traced, own_new=4), (0.26, "length"))
        # Nothing borrowed, two thirds of its own code ran only for answers identical to the status quo's: the column prints
        # 67%, and there is no tag.
        retyped = {"theory": "x", "sharing": {"imported_share": 0.666, "borrowed_share": 0.0, "retyped_share": 0.666}}
        self.assertFalse(html.mostly_imported(retyped))
        # A borrowed file that is in the description length and never ran (milne on the real board) does not bring the tag.
        self.assertFalse(html.mostly_imported(dict(retyped, description_bits=100.0, metadata={"borrowed_code_bits": 84.0})))
        self.assertEqual(html.imported_share(retyped), (0.666, "trace"))
        # By the percentage: 50% is not more than half.
        self.assertFalse(html.mostly_imported({"theory": "x", "sharing": {"imported_share": 0.504, "borrowed_share": 0.3}}))
        self.assertTrue(html.mostly_imported({"theory": "x", "sharing": {"imported_share": 0.506, "borrowed_share": 0.3}}))
        # 46% in borrowed files and 51% of its own lines run only for another row's answers: 96% imported, and tagged.
        self.assertTrue(html.mostly_imported({"theory": "x", "sharing": {"imported_share": 0.961, "borrowed_share": 0.455, "retyped_share": 0.506}}))
        self.assertIn("more than half of the code it runs is another row's: borrowed files, plus its own lines that ran only for another row's answers", self.page)      # the legend line of the tag
        self.assertIn('mostly imported</small>', line_of(self.summary, "lean-rival"))
        self.assertNotIn("mostly imported", line_of(self.summary, "told-more-knows-less"))
        self.assertIn('<span class="two"><i style="width:10.0%"></i><u style="width:90.0%"></u></span>', line_of(self.summary, "lean-rival"))
        self.assertIn("small.imp{background:#d9661f", self.page)
        self.assertIn(".two u{background:#d9661f}", self.page)

    def test_passes_known_beforehand_are_printed_apart(self):
        # The status quo has two firm passes of its own, one on an eval whose author knew the answer: 'N + S' = '1 + 1', in two
        # colours, never '2'.
        self.assertEqual((self.tally["status-quo"]["N"], self.tally["status-quo"]["S"], self.tally["status-quo"]["any"]), (1, 1, 2))
        quo = line_of(self.summary, "status-quo")
        self.assertIn('<b class="n">1</b><span class="pl"> + </span><b class="s">1</b></td>', quo)
        self.assertIn("The status quo has 1 + 1.", self.page)
        self.assertIn("+1 known beforehand</text>", self.page)     # the whisker on the chart says what it is
        # atomic: one firm pass, known beforehand: the cell prints the firm passes of any kind (1 of 1), and the bar is blue-grey
        self.assertIn('<b>1</b><span class="of">/1</span><span class="stk"><i class="sk" style="width:100.0%"></i></span><small>closeness 80%</small>', line_of(self.packs, "status-quo"))
        self.assertIn('<b>1</b><span class="of">/1</span><span class="stk"><i class="sk" style="width:100.0%"></i></span></td>', quo)    # and the era cell of that eval
        self.assertNotIn("selected)", self.page.replace("own_selected)", ""))     # the old word is printed nowhere
        hydrogen = next(line for line in self.board.splitlines() if ">hydrogen</th>" in line)
        self.assertIn('<td class="p k" title="status-quo', hydrogen)           # the cell carries the mark
        self.assertIn("KNOWN BEFOREHAND: the author of this eval knew this answer", hydrogen)
        # The board's own numbers are the authority: row['N'], row['S'] and cell['counts_as'] (a table that passes is a lookup).
        board = board_with_distinct()
        rows = {row["theory"]: row for row in board["theories"]}
        rows["_oracle"].update(N=0, S=0)
        for key in ("_oracle::atomic/hydrogen", "_oracle::gravity/mercury"):
            board["cells"][key]["counts_as"] = "lookup"
        tally = html.tallies(board)
        self.assertEqual((tally["_oracle"]["N"], tally["_oracle"]["lookup"], tally["_oracle"]["any"]), (0, 2, 2))
        oracle = line_of(table(html.render(board), "summary"), "_oracle")
        self.assertIn('<b class="n">0</b><span class="pl"> + </span><b class="s">0</b><small class="also">+2 looked up</small></td>', oracle)

    def test_a_row_that_imports_is_charged_and_not_credited(self):
        # lean-rival: 30 kbit of which 27 borrowed; its one firm pass is the status quo's answer run from borrowed code.
        self.assertEqual((self.tally["lean-rival"]["N"], self.tally["lean-rival"]["borrowed"]), (0, 1))
        rows = html.ordered_theories(self.data, self.tally)
        own = lambda row: float(self.tally[row["theory"]]["N"])      # noqa: E731
        # The parts of the status quo are candidates for the frontier like any row: general relativity passes as much with a tenth of the length.
        self.assertEqual([row["theory"] for row in html.frontier(rows, own, "status-quo")], ["general-relativity"])
        self.assertEqual([row["theory"] for row in html.frontier(rows, lambda row: html.adds(row, "status-quo"), "status-quo", with_reference=False)], [])
        self.assertIn("◆ frontier", line_of(self.summary, "general-relativity"))
        self.assertNotIn("◆ frontier", line_of(self.summary, "lean-rival"))
        rival = line_of(self.summary, "lean-rival")
        # N = 0 and S = 0; its one firm pass is borrowed and is named in the small grey line.
        self.assertIn('class="ps own"', rival)
        self.assertIn('<b class="n">0</b><span class="pl"> + </span><b class="s">0</b><small class="also">+1 borrowed</small></td>', rival)
        self.assertIn("not its own: 1 firm pass borrowed from another row", rival)
        self.assertIn('<td class="dl" data-v="30000.0" title="own code 2.0 kbit + borrowed code 27.0 kbit (charged in full)', rival)
        self.assertIn("<b>30.0</b></td>", rival)
        # One 'imported' number: from the trace, 90%; the borrowed share of the description length is in the tooltip.
        self.assertIn('<td class="im" data-v="0.90000"', rival)
        self.assertIn("of its description length, 90% is borrowed code", rival)
        self.assertIn('<b>90%</b><span class="two"><i style="width:10.0%"></i><u style="width:90.0%"></u></span></td>', rival)
        self.assertIn("<small>420 B ran, 1 sector</small>", rival)                # one sector: nothing to share, and it says so
        quo = line_of(self.summary, "status-quo")
        self.assertIn("<b>10%</b><small>of 12.6 kB run</small>", quo)             # lines shared between sectors, with the executed bytes
        self.assertIn("not a measure of the idea", quo)
        self.assertNotIn("unification", self.summary.lower())
        self.assertIn("Elegance", self.page)
        self.assertLess(self.page.index("<h3>Elegance</h3>"), self.page.index("<h3>Beyond the status quo"))
        self.assertEqual(self.page.count("<svg"), 1)                 # one chart; what the status quo lacks is said in words
        self.assertIn("<p>No theory passes something the status quo does not.</p>", self.page)
        # Every one of its counted answers is the status quo's: the tag says so where the name is.  Not said of a part.
        self.assertIn('all answers = status quo</small>', rival)
        self.assertNotIn("all answers = status quo", line_of(self.summary, "general-relativity"))
        self.assertNotIn("all answers = status quo", line_of(self.summary, "told-more-knows-less"))

    def test_areas_of_physics(self):
        # One small square per area of physics, in a fixed order: green where the row has a pass of its own, blue-grey where it
        # has only passes known beforehand, pale where its passes are not its own, red where it answers and passes nothing, dark
        # where it is out of scope.  A unified theory would be green in every square; a stapled one is pale in every square.
        self.assertEqual(html.page_sectors(self.data), ["gravitation", "quantum"])
        quo = line_of(self.summary, "status-quo")
        self.assertIn('<td class="sq" data-v="1.01" title="gravitation: passes of its own; quantum: passes only on answers known beforehand">'
                      '<span class="strip"><i class="sg"></i><i class="sk"></i></span></td>', quo)
        self.assertIn('<span class="strip"><i class="ss"></i><i class="so"></i></span>', line_of(self.summary, "lean-rival"))
        self.assertIn('<span class="strip"><i class="sr"></i><i class="sr"></i></span>', line_of(self.summary, "told-more-knows-less"))
        self.assertIn("A unified theory would be green in every square; a stapled one is pale in every square.", self.page)
        self.assertLess(self.summary.index("N + S<br>"), self.summary.index("areas<br>of physics"))
        # The board's own strip is the authority where it has one.
        board = board_with_distinct()
        next(row for row in board["theories"] if row["theory"] == "lean-rival").update(sector_strip={"gravitation": "own", "quantum": "own"}, areas_with_own_pass=2)
        page = html.render(board)
        self.assertIn('<td class="sq" data-v="2.00"', line_of(table(page, "summary"), "lean-rival"))
        # The caption under the table is computed: who is green in two areas, and whether any theory shares lines between them.
        self.assertIn("1 theory other than the status quo and its parts is green in two or more areas: lean-rival.</p>", page)
        self.assertIn("No theory other than the status quo and its parts is green in two areas.</p>", self.page)
        next(row for row in board["theories"] if row["theory"] == "status-quo")["sharing"]["shared_core"] = 0.0
        self.assertIn("lean-rival; and no theory at all has passes of its own in two areas that run through the same lines of its code.</p>", html.render(board))

    def test_beyond_the_status_quo_in_words(self):
        # The second chart is three lines of text: who passes something the status quo does not, and on which question.
        board = board_with_distinct()
        rows = {row["theory"]: row for row in board["theories"]}
        rows["told-more-knows-less"]["versus_reference"].update(distinct_firm_pass=1, own_code_firm_pass=1)
        board["cells"]["told-more-knows-less::gravity/mercury"] = cell("PASS", 1.0, versus_reference="better", own_code=True)
        rows["_oracle"]["versus_reference"].update(distinct_firm_pass=2)
        page = html.render(board)
        self.assertIn("Passes something the status quo does not: <b>told-more-knows-less</b> 1 (Perihelion of Mercury). Nobody else.", page)
        self.assertIn("Not theories, for reference: _oracle 2", page)
        # a caveat on the answer: the eval is not named (the search of the cells does not find what the board counts)
        board["cells"]["told-more-knows-less::gravity/mercury"]["flags"] = ["in-sample"]
        self.assertIn("<b>told-more-knows-less</b> 1. Nobody else.", html.render(board))

    def test_retyping_the_status_quo_is_not_height_on_the_chart(self):
        # A row whose own code gives the status quo's answer again: the pass is named in the small line ('+1 = status quo')
        # and is left out of N, of the height on the Elegance chart, of the order of the rows and of the frontier (reviewer PG1).
        board = board_with_distinct()
        rows = {row["theory"]: row for row in board["theories"]}
        rows["told-more-knows-less"]["packs"]["gravity"].update(PASS=1)
        rows["told-more-knows-less"]["counted_PASS"] = 1
        board["cells"]["told-more-knows-less::gravity/mercury"] = cell("PASS", 1.0, versus_reference="identical", own_code=True)
        tally = html.tallies(board)
        mine = tally["told-more-knows-less"]
        self.assertEqual((mine["N"], mine["identical"], mine["any"]), (0, 1, 1))
        ordered = html.ordered_theories(board, tally)
        by_name = {row["theory"]: row for row in ordered}
        self.assertEqual(html.elegance(by_name["told-more-knows-less"], tally, "status-quo"), 0.0)
        self.assertEqual(html.elegance(by_name["general-relativity"], tally, "status-quo"), 1.0)       # a part is counted in full
        page = html.render(board)
        line = line_of(table(page, "summary"), "told-more-knows-less")
        self.assertIn('<b class="n">0</b><span class="pl"> + </span><b class="s">0</b><small class="also">+1 = status quo</small></td>', line)
        self.assertIn("not its own: 1 firm pass by its own code on answers identical to the status quo&#x27;s", line)
        self.assertIn("No theory other than the status quo and its parts has a firm pass by its own code on an answer that is not the status quo&#39;s.", page)
        # A leader whose passes are refits of data the status quo already fits is named as that in the caption (reviewer PG1).
        rows["told-more-knows-less"]["metadata"] = {"parameters": {"fitted": 3}}
        board["cells"]["told-more-knows-less::gravity/mercury"] = cell("PASS", 1.0, versus_reference="same", own_code=True, flags=["in-sample"])
        page = html.render(board)
        self.assertIn("has more than 1 firm pass by its own code on answers that are not the status quo&#39;s (told-more-knows-less).", page)
        self.assertIn("told-more-knows-less (a model with 3 fitted numbers): 1 of 1 on evals that the status quo also passes firmly, 1 of 1 on data its own numbers were fitted to (in-sample), all in gravity.", page)
        self.assertIn("they are not runners-up", page)
        self.assertNotIn("are the standard cosmology", page)        # said only of the three rows that declare it

    def test_the_charts_are_scaled_to_the_theories(self):
        # A lookup table of the answers does not set the scale: the axis ends one step above the highest theory, and a reference
        # mark above it is a note at the top edge with its number (cold read 1: every real theory sat in the bottom third).
        rows = [{"theory": "a", "kind": "alternative"}, {"theory": "lib-b", "kind": "engineering"}, {"theory": "_oracle", "kind": "fixture"}]
        value = lambda row: {"a": 28.0, "lib-b": 44.0, "_oracle": 73.0}[row["theory"]]      # noqa: E731
        self.assertEqual(html.chart_top(rows, value), (30.0, 5))
        self.assertEqual(html.chart_top(rows, lambda row: 1.0 if row["theory"] == "a" else 5.0), (2.0, 1))
        ordered = html.ordered_theories(self.data, self.tally)
        svg, edge, named = html.chart(self.data, ordered, self.tally, "own", 1.0, 1, "passes")
        self.assertIn("_oracle, a lookup table of the answers: 2 ↑<title>", svg)
        self.assertNotIn("_oracle", named)
        self.assertNotIn("_oracle", edge)
        # No two names on a chart overlap, and no name is written over a point.
        boxes = [(float(x), float(y), len(text)) for x, y, text in __import__("re").findall(r'<text x="([\d.]+)" y="([\d.]+)" font-size="11.5" fill="[^"]+"[^>]*>([^<]+)<title>', svg)]
        for index, (x, y, length) in enumerate(boxes):
            for other_x, other_y, other_length in boxes[index + 1:]:
                self.assertFalse(abs(y - other_y) < 12 and x < other_x + 6.3 * other_length and other_x < x + 6.3 * length, (x, y, other_x, other_y))

    def test_two_quantities_never_mixed(self):
        # N, the passes of its own (the chart, the first table, the cards, the headline), and the firm passes of any kind (the
        # cells by age and by pack, with a bar that says what kind).  Both are defined once, in the one-minute box.
        self.assertEqual([(self.tally[name]["N"], self.tally[name]["S"], self.tally[name]["same"], self.tally[name]["any"]) for name in ("status-quo", "general-relativity", "lean-rival")],
                         [(1, 1, 0, 2), (1, 0, 0, 1), (0, 0, 1, 1)])
        by_name = {row["theory"]: row for row in self.data["theories"]}
        self.assertEqual(html.elegance(by_name["status-quo"], self.tally, "status-quo"), 1.0)
        self.assertEqual(html.elegance(by_name["general-relativity"], self.tally, "status-quo"), 1.0)     # a part: its answers are counted in full
        quo = line_of(self.summary, "status-quo")
        self.assertIn('<b class="n">1</b><span class="pl"> + </span><b class="s">1</b></td>', quo)
        self.assertIn("N, its passes of its own: 1 of 2 counted evals", self.page)      # the chart plots the same N
        self.assertIn("Two quantities are printed, and never mixed.", self.page)

    def test_a_constant_answer_is_counted_apart(self):
        # A firm pass by one constant that no change of the question moved is not in N, for any row, the status quo and its
        # parts included: many questions are null tests, and a row that says 'nothing happens' to everything passes them.
        board = board_with_distinct()
        board["cells"]["status-quo::gravity/mercury"]["flags"] = ["insensitive"]         # an older board: read from the flags
        board["cells"]["general-relativity::gravity/mercury"]["counts_as"] = "constant"   # the board says it itself
        board["theories"].append(theory("_nothing_happens", "fixture", 0.1, 0.0, {"atomic": pack(0.0, 0, 1, 1), "gravity": pack(1.0, 1, 1, 1)}, answers=2))
        board["theories"][-1]["description_bits"] = 900.0
        board["cells"]["_nothing_happens::gravity/mercury"] = cell("PASS", 1.0, flags=["asserted-null"], own_code=True)
        board["cells"]["_nothing_happens::atomic/hydrogen"] = cell("FAIL", 0.0)
        tally = html.tallies(board)
        self.assertEqual([(tally[name]["N"], tally[name]["constant"], tally[name]["any"]) for name in ("status-quo", "general-relativity", "_nothing_happens")],
                         [(0, 1, 2), (0, 1, 1), (0, 1, 1)])
        page = html.render(board)
        quo = line_of(table(page, "summary"), "status-quo")
        self.assertIn('<b class="n">0</b><span class="pl"> + </span><b class="s">1</b><small class="also">+1 constant</small></td>', quo)
        self.assertIn("1 of its firm passes is one constant that no change of the question moved: on a null test that is the right answer, and the fixture _nothing_happens gets it too", quo)
        # the age cell: a firm pass of any kind (1 of 1), and the bar has the colour of a constant
        self.assertIn('<b>1</b><span class="of">/1</span><span class="stk"><i class="sc" style="width:100.0%"></i></span></td>', quo)
        self.assertIn(".stk i.sc{background:repeating-linear-gradient", page)
        self.assertIn("a constant answer on a question where a constant passes</span>", page)         # the legend of the bar
        self.assertIn('<span class="strip"><i class="ss"></i><i class="sk"></i></span>', quo)         # a square whose only passes are constants is pale
        self.assertIn("<b>The status quo passes 0 of the 2 counted questions with an answer of its own that is not a constant</b>; "
                      "1 more is a null test on which a constant passes, and 1 more was known beforehand", page)
        self.assertIn("A firm pass by a constant answer (no effect, zero) is counted apart: many questions are null tests", page)
        # the fixture that answers zero to everything is a note on the chart, with the number of its passes
        self.assertIn("_nothing_happens, a fixture that answers zero to every question: 1 firm passes on the counted evals (null tests, where zero is the right answer)<title>", page)
        mercury = next(line for line in table(page, "board").splitlines() if ">mercury</th>" in line)
        self.assertIn("a constant that nothing probes: the answer does not respond to any change of the question", mercury)

    def test_what_the_board_says_about_a_cell_is_in_its_tooltip(self):
        board = board_with_distinct()
        board["cells"]["status-quo::gravity/mercury"].update(withheld_constants=["m_W", "alpha"], note="derived  from the\n geodesic equation", flags=["circular-pair"])
        board["cells"]["lean-rival::atomic/hydrogen"].update(withheld_constants=["alpha"])
        body = table(html.render(board), "board")
        mercury = next(line for line in body.splitlines() if ">mercury</th>" in line)
        self.assertIn("this row reads the measured m_W, alpha in another module; the constant was withheld from it for this question", mercury)
        self.assertIn("one relation read in both directions by two modules of this theory; not a pass without caveat", mercury)
        self.assertIn("the theory&#x27;s note: derived from the geodesic equation", mercury)
        hydrogen = next(line for line in body.splitlines() if ">hydrogen</th>" in line)
        self.assertIn("in its own words: atoms are not gravity&#10;this row reads the measured alpha in another module", hydrogen)   # an abstention keeps its reason

    def test_the_table_by_sector_and_pack(self):
        # The packs stand under their sectors, in the order of the page; the rows are those of the first table in the same order.
        head = self.packs.split("</thead>", 1)[0]
        self.assertLess(head.index('class="sec">gravitation<'), head.index('class="sec">quantum<'))
        self.assertLess(head.index(">gravity "), head.index(">atomic "))
        order = lambda body: [line.split("</span>", 1)[1].split("<", 1)[0] for line in body.splitlines() if line.startswith('<tr class="k-')]     # noqa: E731
        self.assertEqual(order(self.packs), order(self.summary))
        # No mean over the sectors is printed in this table (it ranked a patchwork above a theory and contradicted N); the
        # closeness is the small line of a pack cell, and the mean stays in the tooltip of a column head of the board, never
        # without the part of it that is the row's own (reviewer P1).
        self.assertNotIn("mean", head)
        self.assertNotIn('class="uni"', self.packs)
        self.assertIn("closeness, mean over sectors, 50.0%, of which its own 0.0%", self.board)
        # The whole table can be closed; it is open by default.
        self.assertLess(self.page.index('<details class="sect" open>'), self.page.index('id="packs"'))
        self.assertLess(self.page.index('id="packs"'), self.page.index('id="h-stances"'))

    def test_preview_pack_is_shown_and_not_counted(self):
        self.assertEqual(html.counted_packs(dict(self.data, packs=["atomic", "gravity", "matter"])), ["atomic", "gravity"])
        self.assertIn('class="pkh pv"', self.packs)
        self.assertIn('>matter and heat <span>(preview)</span></th>', self.packs)     # a sector of previews is not one of the sectors of the mean
        self.assertIn('class="sec">gravitation</th>', self.packs)
        self.assertIn('<td class="pk pv" data-v="1"', line_of(self.packs, "status-quo"))
        self.assertIn("not counted: 1 of 1 pass", line_of(self.packs, "status-quo"))
        self.assertIn('<tr class="pack preview pk-matter" id="pack-matter">', self.board)
        self.assertIn("preview: no eval of this pack is counted", self.board)

    def test_badge_for_an_answer_that_is_not_its_own(self):
        hydrogen = next(line for line in self.board.splitlines() if ">hydrogen</th>" in line)
        self.assertIn("= not its own: = bohr; same calculation as bohr (declared)", hydrogen)
        self.assertRegex(hydrogen, r'<td class="nh t s" title="told-more-knows-less[^>]*>~<small><i>=</i>40</small>')
        mercury = next(line for line in self.board.splitlines() if ">mercury</th>" in line)
        self.assertIn('<td class="nh f k" title="told-more-knows-less', mercury)   # changed after data: marked like a selected cell
        self.assertIn("CHANGED AFTER DATA", mercury)

    def test_eras(self):
        # Each eval row carries the tag of its age and an order by age; the headings of the ages wait, hidden, for the switch.
        hydrogen = next(line for line in self.board.splitlines() if ">hydrogen</th>" in line)
        mercury = next(line for line in self.board.splitlines() if ">mercury</th>" in line)
        self.assertIn('<span class="era e-einstein"', hydrogen)
        self.assertIn('<span class="era e-newton"', mercury)
        order = lambda line: int(line.split('style="order:', 1)[1].split('"', 1)[0])     # noqa: E731
        self.assertLess(order(mercury), order(hydrogen))           # by age, Newton's comes first; by pack, atoms do
        self.assertLess(self.board.index(">hydrogen</th>"), self.board.index(">mercury</th>"))
        heading = next(line for line in self.board.splitlines() if 'id="era-newton"' in line)
        self.assertLess(order(heading), order(mercury))
        self.assertIn("table.board tr.erah,table.board .pn{display:none}", self.page)
        # The age cells of the first table: firm passes of any kind out of the counted evals of that age, and a bar of their kinds.
        quo = line_of(self.summary, "status-quo")
        # newton: mercury, a pass of its own: the bar is all green
        self.assertIn('<td class="er" data-v="1.00000"', quo)
        self.assertIn('<b>1</b><span class="of">/1</span><span class="stk"><i class="sg" style="width:100.0%"></i></span></td>', quo)
        # einstein: hydrogen, passed, known beforehand: a firm pass (1 of 1), and the bar is blue-grey: neither green nor red
        self.assertIn('<b>1</b><span class="of">/1</span><span class="stk"><i class="sk" style="width:100.0%"></i></span></td>', quo)
        rival = line_of(self.summary, "lean-rival")
        # its newton cell holds only the status quo's answer: a firm pass, pale; it does not answer the einstein eval: dark, not red
        self.assertIn('<b>1</b><span class="of">/1</span><span class="stk"><i class="ss" style="width:100.0%"></i></span></td>', rival)
        self.assertIn('<td class="er none" data-v="-1"', rival)
        self.assertIn('–<span class="of">/1</span><span class="stk"><i class="so" style="width:100.0%"></i></span></td>', rival)
        failing = line_of(self.summary, "told-more-knows-less")    # a tension and a fail: answered, no pass: red
        self.assertEqual(failing.count('<b>0</b><span class="of">/1</span><span class="stk"><i class="sr" style="width:100.0%"></i></span>'), 2)
        self.assertIn(".stk i.sr{background:#d9412f}", self.page)
        self.assertIn("answered, no pass</span>", self.page)       # the legend of the bar

    def test_ages_of_discovery(self):
        # A small matrix above the first table: one row per age, one column per theory of a short list; the cell is the age
        # cell of the first table (firm passes of any kind, and the bar of their kinds).
        ages = table(self.page, "ages")
        self.assertLess(self.page.index('id="h-ages"'), self.page.index('id="h-economy"'))
        self.assertIn("An <b>age</b> is the period of physics in which a kind of measurement was first decided", self.page)
        head = ages.split("</thead>", 1)[0]
        self.assertLess(head.index("status-quo<span>the status quo</span>"), head.index("general-relativity<span>a part of the status quo</span>"))
        self.assertNotIn("lean-rival", head)                        # no pass of its own: not one of the two added columns
        newton = next(line for line in ages.splitlines() if "Newton, to 1800" in line)
        self.assertIn("mechanics and gravitation · 1 counted eval<", newton)
        self.assertEqual(newton.count('<td class="er'), 2)
        einstein = next(line for line in ages.splitlines() if "Einstein, 1895–1930" in line)
        self.assertIn('<b>1</b><span class="of">/1</span><span class="stk"><i class="sk" style="width:100.0%"></i></span>', einstein)      # the status quo: passed, known beforehand
        self.assertIn('<td class="er none" data-v="-1"', einstein)   # general relativity answers nothing of that age: dark, not red
        total = next(line for line in ages.splitlines() if "all ages" in line)
        self.assertIn('<b>2</b><span class="of">/2</span><span class="stk"><i class="sg" style="width:50.0%"></i><i class="sk" style="width:50.0%"></i></span>', total)
        # The two added columns are the other theories with the most passes of their own, named with their N.
        board = board_with_distinct()
        board["cells"]["told-more-knows-less::gravity/mercury"] = cell("PASS", 1.0, versus_reference="same", own_code=True)
        page = html.render(board)
        self.assertIn("told-more-knows-less<span>historical</span>", table(page, "ages"))
        self.assertIn("The last column is the other theory with the most passes of its own: <i>told-more-knows-less</i> (N = 1).", page)
        # the columns: the status quo, its parts that answer anything, newton, the theories with the most passes of their own
        head = table(page, "ages").split("</thead>", 1)[0]
        self.assertEqual(re.findall(r"</span>([a-z-]+)<span>", head), ["status-quo", "general-relativity", "told-more-knows-less"])
        self.assertNotIn('id="ages"', html.render(tiny_board()))    # a board without ages: no empty section

    def test_one_question_worked(self):
        # Near the top: the question of one eval, the measurement with its error and four answers with their verdicts, the
        # status quo's first.  The error is printed to three figures, so that the printed numbers give the printed distance.
        board = board_with_distinct()
        board["evals"].append({"id": "gravity/mercury-perihelion", "title": "Perihelion", "counts": True, "era": "einstein"})
        board["theories"].append(theory("newton", "historical", 0.1, 0.0, {"atomic": pack(0.0, 0, 0, 1), "gravity": pack(0.0, 0, 1, 2)}, answers=1, worse=1))
        board["cells"]["newton::gravity/mercury-perihelion"] = cell("FAIL", 0.0, sigma=12576.98, versus_reference="worse")
        board["cells"]["general-relativity::gravity/mercury-perihelion"] = cell("PASS", 1.0, sigma=0.1475, versus_reference="identical")
        board["cells"]["told-more-knows-less::gravity/mercury-perihelion"] = cell("TENSION", 0.9, sigma=4.2)
        board["cells"]["status-quo::gravity/mercury-perihelion"] = cell("PASS", 1.0, sigma=0.1475, own_code=True)
        board["worked_example"] = {"eval": "gravity/mercury-perihelion", "question": "By how much does the perihelion turn <per century>?",
                                   "unit": "arcsec per Julian century", "measured": 42.9812, "error": 0.00341745,
                                   "answers": {"newton": {"value": 0.0, "verdict": "FAIL", "sigma": 12576.98},
                                               "status-quo": {"value": 42.98068502, "verdict": "PASS", "sigma": 0.1475},
                                               "general-relativity": {"value": 42.98068502, "verdict": "PASS", "sigma": 0.1475},
                                               "lean-rival": {"value": 42.98068502, "verdict": "PASS", "sigma": 0.1475},
                                               "told-more-knows-less": {"value": 42.9955, "verdict": "TENSION", "sigma": 4.2},
                                               "_oracle": {"value": 42.9812, "verdict": "PASS", "sigma": 0.0},
                                               "not-on-the-board": {"value": 1.0, "verdict": "FAIL", "sigma": 9.0}}}
        page = html.render(board)
        box = page.split('<div class="example">', 1)[1].split("</div>", 1)[0]
        self.assertLess(page.index('<div class="example">'), page.index('id="h-charts"'))
        self.assertLess(page.index('id="h-findings"'), page.index('<div class="example">'))
        self.assertIn("<b>The question.</b> By how much does the perihelion turn &lt;per century&gt;?", box)
        self.assertIn("<b>The measurement.</b> 42.98120 ± 0.00342 arcsec per Julian century.", box)
        rows = box.split("<tr><th>")[2:]
        self.assertEqual([row.split("</th>")[0] for row in rows], ["status-quo", "newton", "general-relativity", "told-more-knows-less"])
        self.assertIn('<tr><th>status-quo</th><td>42.98069</td><td>0.15 σ</td><td class="p">✓ PASS</td></tr>', box)
        self.assertIn('<tr><th>newton</th><td>0</td><td>12,600 σ</td><td class="f">✗ FAIL</td></tr>', box)      # 42.9812 / 0.00342, to three figures
        self.assertIn('<tr><th>general-relativity</th><td>42.98069</td><td>0.15 σ</td><td class="p">✓ PASS</td></tr>', box)
        # the last: the last in alphabetical order of the other theories that answer it (not a fixture, and on the board)
        self.assertIn('<tr><th>told-more-knows-less</th><td>42.99550</td><td>4.20 σ</td><td class="t">~ TENSION</td></tr>', box)
        self.assertNotIn('class="eq"', box)                          # no '=' marks inside this box
        self.assertEqual(html.worked_example(tiny_board(), []), "")  # a board without that eval: no box
        self.assertEqual(html._figure(42.98068502, 0.00341745), "42.98069")
        self.assertEqual(html._away(12576.98), "12,600 σ")
        self.assertEqual(html._figure(1234.5), "1,234.5")

    def test_add_your_own_theory(self):
        # Two lines: where the instructions are, and the command of the smallest theory with a pass of its own, from its manifest.
        self.assertIn('<div class="example add"><h3>Add your own theory</h3>', self.page)
        self.assertIn('<a href="docs/WRITING_A_THEORY.md">docs/WRITING_A_THEORY.md</a>', self.page)
        with tempfile.TemporaryDirectory() as folder:
            for name, command in (("big", "[python3, big.py]"), ("small", "[python3, main.py]")):
                (Path(folder) / name).mkdir()
                (Path(folder) / name / "theory.yaml").write_text(f"name: {name}\ncommand: {command}\nkind: alternative\n", encoding="utf-8")
            rows = [{"theory": "big", "kind": "alternative", "description_bits": 9000.0}, {"theory": "small", "kind": "alternative", "description_bits": 3000.0},
                    {"theory": "tiny-and-silent", "kind": "alternative", "description_bits": 10.0}]
            tally = {"big": {"own_new": 3}, "small": {"own_new": 1}, "tiny-and-silent": {"own_new": 0}}
            box = html.add_your_own(rows, tally, Path(folder))
            self.assertIn("<code>theories/small</code>, is started by one line of its manifest: <code>command: python3 main.py</code>.", box)
            self.assertNotIn("is started by", html.add_your_own(rows, {}, Path(folder)))       # nobody with a pass of its own: no command line

    def test_nothing_on_the_board_is_cut_off(self):
        # The name column is as wide as the longest eval name needs, the header as high as the longest theory name.
        board = board_with_distinct()
        board["evals"].append({"id": "gravity/" + "a-very-long-name-of-an-eval-" * 3, "title": "long", "counts": False, "era": "newton"})
        board["theories"].append(theory("a-theory-with-a-name-that-is-quite-long-indeed", "alternative", 0.0, 0.0, {}))
        page = html.render(board)
        style = page.split('<table class="board" id="board" style="', 1)[1].split('"', 1)[0]
        sizes = {key: int(value[:-2]) for key, value in (item.split(":") for item in style.split(";"))}
        self.assertGreater(sizes["--name"], 6 * (3 * 28 + len(" not counted")))
        self.assertGreater(sizes["--name-era"], sizes["--name"])    # grouped by era the pack is written before each name
        self.assertGreater(sizes["--head"], 6.5 * len("a-theory-with-a-name-that-is-quite-long-indeed"))
        self.assertNotIn("max-height:168px", page)
        self.assertIn("min-width:var(--name,262px);max-width:var(--name,262px)", page)
        self.assertIn("Calibration fixtures (_patchwork, _oracle, _noise) are columns here; the entries built to fool the scoring are listed in", page)
        self.assertNotIn("red team", page)

    def featured_board(self):
        """The board with the rows this repository was built around: fluid4d (built here, everything borrowed, fails the Bell
        test), a fork (built here, one pass of its own, fails the Bell test) and the collaborator's row (states nothing)."""
        board = board_with_distinct()
        board["evals"].append({"id": "quantum/bell-chsh", "title": "The CHSH combination", "counts": True, "era": "einstein"})
        for name, built in (("fluid4d", True), ("asymmetric-tensor-fork", True), ("asymmetric-tensor", False)):
            board["theories"].append(theory(name, "continuum", 0.3, 0.0, {"atomic": pack(0.0, 0, 0, 1), "gravity": pack(1.0, 1, 1, 1)}, answers=2, identical=1, worse=1,
                                            distinct_firm_pass=0, own_code_firm_pass=0 if name == "fluid4d" else 1))
            board["theories"][-1].update(description_bits=52400.0, built_here=built, metadata={"own_code_bits": 20000.0, "borrowed_code_bits": 30000.0}, unseen_share=0.95 if built else None)
            if built:
                board["theories"][-1]["stances"] = {"entanglement": "local-hidden-variables"}
                board["cells"][f"{name}::quantum/bell-chsh"] = cell("FAIL", 0.2, sigma=29.789, versus_reference="worse", own_code=True)
            board["cells"][f"{name}::gravity/mercury"] = (cell("PASS", 1.0, versus_reference="identical", flags=["borrows:status-quo"], own_code=False) if name == "fluid4d" else
                                                          cell("PASS", 1.0, versus_reference="same", own_code=True))
        board["cells"]["fluid4d::atomic/hydrogen"] = cell("FAIL", 0.1, sigma=766962750.0, versus_reference="worse", own_code=True)
        board["evals"] += [{"id": "quantum/double-slit-electrons", "title": "Electrons through two slits", "counts": False, "era": "einstein"},
                           {"id": "quantum/hom-quantum-dot", "title": "Two photons at one beam splitter", "counts": False, "era": "modern"}]
        board["cells"].update({"classical-particle::quantum/double-slit-electrons": cell("FAIL", 0.0, sigma=577.7), "classical-wave-light::quantum/hom-quantum-dot": cell("FAIL", 0.0, sigma=388.7),
                               "status-quo::quantum/double-slit-electrons": cell("TENSION", 0.9, sigma=1.77), "status-quo::quantum/hom-quantum-dot": cell("PASS", 1.0, sigma=0.74)})
        return board

    def test_the_rows_this_repository_was_built_around(self):
        # A box directly under 'What this run shows': one card per row, every number and both sentences computed from the board.
        board = self.featured_board()
        page = html.render(board)
        self.assertLess(page.index('id="h-findings"'), page.index('id="h-featured"'))
        self.assertLess(page.index('id="h-featured"'), page.index('<div class="example">') if '<div class="example">' in page else page.index('id="h-charts"'))
        box = page.split('id="h-featured"', 1)[1].split("<h2", 1)[0]
        cards = box.split('<div class="card"')[1:]
        self.assertEqual([card.split("<h3>")[1].split("</h3>")[0] for card in cards], ["fluid4d", "asymmetric-tensor-fork", "asymmetric-tensor", "_patchwork"])
        fluid = cards[0]
        self.assertIn("<tr><th>firm passes of any kind</th><td>1 of 3</td></tr>", fluid)
        self.assertIn("<tr><th>of which its own (N)</th><td><b>0</b></td></tr>", fluid)
        self.assertIn("<tr><th>its own, known beforehand (S)</th><td>0</td></tr>", fluid)
        self.assertIn("<tr><th>identical to the status quo&#39;s, borrowed or looked up</th><td>1</td></tr>", fluid)
        self.assertIn("<tr><th>description length</th><td>52.4 kbit</td></tr>", fluid)
        self.assertIn("<tr><th>imported</th><td>57% of the description length</td></tr>", fluid)        # no trace on this board: said of what it is a share
        # its firm passes of any kind by age, in small type with the same bar: these rows are not columns of the matrix of ages
        self.assertIn('<p class="ages5"', fluid)
        self.assertIn('<span>Newton <b>1</b>/1<span class="stk"><i class="ss" style="width:100.0%"></i></span></span>', fluid)
        self.assertNotIn("fluid4d", table(page, "ages"))
        self.assertNotIn("asymmetric-tensor", table(page, "ages"))
        self.assertIn("<td>95%</td>", fluid)
        # hydrogen: the status quo passes it (known beforehand); bell-chsh: the status quo does not answer it
        # the same definition as the column 'worse verdict' of the first table, the furthest from the measurement first
        self.assertIn("<p><b>Worse verdict than the status quo</b> on 2 counted evals: hydrogen (more than 1,000σ), bell-chsh (29.8σ).</p>", fluid)
        self.assertIn("<p><b>Worse verdict than the status quo</b> on 1 counted eval: bell-chsh (29.8σ).</p>", cards[1])
        self.assertIn("<p><b>Worse verdict than the status quo</b> on no counted eval.</p>", cards[3])
        self.assertIn('<span>Einstein –/2<span class="stk">', cards[2])        # it answers nothing of that age: a dash, as in the first table
        self.assertIn('<p class="links">Its own papers: <a href="theories/fluid4d/README.md">README.md</a>', fluid)       # the row's own papers, by relative links
        self.assertIn("<p><b>Passes of its own:</b> none.</p>", fluid)
        self.assertIn("<p><b>Passes of its own:</b> mercury.</p>", cards[1])
        self.assertIn("<td>not stated</td>", cards[2])               # the collaborator's row says nothing about what it invokes
        self.assertIn('<p class="verdict">Both rows built here treat matter as a local medium and fail the Bell tests (bell-chsh: fluid4d 29.8σ, asymmetric-tensor-fork 29.8σ).</p>', box)
        # and a second sentence for the double slit and the two-photon dip, which says what the cells say
        self.assertIn('<p class="verdict">A classical particle fails the double slit with electrons (578σ; shown, not counted) and a classical wave fails the two-photon dip '
                      '(389σ; shown, not counted); the status quo is in tension on the double slit (1.8σ) and passes the two-photon dip.</p>', box)
        # No row shares lines between two areas of physics: the sentence says that too.
        next(row for row in board["theories"] if row["theory"] == "status-quo")["sharing"]["shared_core"] = 0.0
        self.assertEqual(html.render(board).count("in two areas that run through the same lines of its code"), 1)     # said once, under the first table
        self.assertNotIn('id="h-featured"', self.page)              # a board without these rows: no box
        # These rows are never folded, in either table; on the full board their columns stand right after the parts, marked.
        for index in range(4):
            board["theories"].append(theory(f"quiet-{index}", "historical", 0.0, 0.0, {"atomic": pack(0.0, 0, 0, 1), "gravity": pack(0.0, 0, 0, 1)},
                                            distinct_firm_pass=0, own_code_firm_pass=0))
        page = html.render(board)
        for name in ("summary", "packs"):
            body = table(page, name)
            self.assertIn(" z z-", line_of(body, "quiet-1"))
            self.assertNotIn(" z z-", line_of(body, "fluid4d"))       # N = 0, and still not folded
        head = table(page, "board").split("</thead>", 1)[0]
        names = [part.split("</div>")[0].split("<div>")[1] for part in head.split('<th class="th')[1:]]
        self.assertEqual(names[:5], ["status-quo", "general-relativity", "fluid4d", "asymmetric-tensor-fork", "asymmetric-tensor"])
        self.assertIn('<th class="th ft"', head)
        self.assertIn('table.board thead th.ft div::before{content:"★ "', page)
        # The chart names them wherever they fall, and the stance table lists the row that states nothing.
        self.assertRegex(page, r'<text x="[\d.]+" y="[\d.]+" font-size="11.5" fill="[^"]+"[^>]*>fluid4d<title>')
        stances = table(page, "stances")
        self.assertEqual(line_of(stances, "asymmetric-tensor").count('<td class="ns"'), 7)      # one sign for 'says nothing' in every cell
        self.assertIn('<p class="meta cut">asymmetric-tensor states nothing here: the collaborator&#39;s row is kept untouched.</p>', page)     # and the sentence once, under the table

    def test_a_pack_can_be_shown_alone(self):
        # Nothing is dropped from the board by default; one radio button per pack (no script) shows that pack alone, without the
        # columns of the theories that answer nothing in it.  A pack in which every theory fails says why under its heading.
        self.assertIn('<input type="radio" name="focus" class="fold" id="focus-all" checked', self.page)
        self.assertLess(self.page.index('id="focus-atomic"'), self.page.index('<table class="board"'))
        self.assertIn("#focus-atomic:checked ~ table.board tbody tr:not(.pk-atomic){display:none!important}", self.page)
        # atomic: general-relativity (column 3), lean-rival (4) and _patchwork answer nothing there
        self.assertIn("#focus-atomic:checked ~ table.board :is(td,th):is(:nth-child(3),:nth-child(4)", self.page)
        self.assertIn('<label class="fo" for="focus-atomic">show only this pack, and hide the theories that answer nothing in it</label>', self.board)
        self.assertIn('<label class="fa" for="focus-all">show all packs and all theories again</label>', self.board)
        tools = next(line for line in self.board.splitlines() if line.startswith('<tr class="pack tools pk-atomic">'))
        self.assertIn("no theory passes here, apart from answers known beforehand: where a theory answers, the measurement is far more precise than any calculation in this repository", tools)
        self.assertNotIn("far more precise", next(line for line in self.board.splitlines() if line.startswith('<tr class="pack tools pk-gravity">')))
        self.assertIn("group by age instead of by pack", self.page)

    def test_stances_are_shown_and_not_scored(self):
        stances = table(self.page, "stances")
        self.assertIn("A stance is <b>not scored</b>", self.page)
        self.assertEqual(stances.count("<tr class="), 2)           # only the rows that state one
        rival = line_of(stances, "lean-rival")
        self.assertIn('title="lean-rival: its source says so on p. 3">allowed</td>', rival)
        self.assertIn(">11</td>", rival)
        self.assertIn('<td class="ns"', rival)                     # what it does not state is a dot, not a blank
        self.assertEqual(html._dimensions({"stances": {"spacetime_dimensions": "3 space + time"}}), 4)
        self.assertEqual(html._dimensions({"stances": {"spacetime_dimensions": "3 + 1, emergent"}}), 4)
        self.assertEqual(html._dimensions({"stances": {"spacetime_dimensions": "emergent; not fixed at 3 + 1 by the model"}}), 4)
        self.assertEqual(html._dimensions({"stances": {"spacetime_dimensions": "4, with fields living on a 14 dimensional bundle over it"}}), 4)
        self.assertEqual(html._dimensions({"stances": {"spacetime_dimensions": "10 (11 at strong coupling), of which 6 (7) are compact"}}), 10)
        # The unseen share stands in the first column, as in the first table (declared, or inherited and through whom).
        self.assertIn("unseen share of<br>the cosmic energy</th>", stances.split("</thead>", 1)[0])
        self.assertIn('class="uni un"', rival)
        self.assertIn("<b>95%</b>", rival)
        # An answer longer than a line is cut in its cell; the whole of it is in the tooltip and in a list under the table.
        board = board_with_distinct()
        long = "4 at large scales, about 2 at short distances (the spectral dimension runs), by the simulations"
        next(row for row in board["theories"] if row["theory"] == "lean-rival")["stances"]["spacetime_dimensions"] = {"value": long, "because": "its review"}
        page = html.render(board)
        rival = line_of(table(page, "stances"), "lean-rival")
        self.assertIn(f'<td class="st cut" title="lean-rival: {long} — its review">4 at large scales, about 2 at short distances (the spectral …</td>', rival)
        self.assertIn(f"<li><b>lean-rival</b>, spacetime dimensions: {long}</li>", page)
        self.assertIn("The 1 answer that is cut short above (…), in full</summary>", page)
        self.assertNotIn('class="how cut"', self.page)

    def test_unseen_share(self):
        rival = line_of(self.summary, "lean-rival")
        self.assertIn("<b>95%</b>", rival)
        self.assertIn("a medium (95% of the cosmic energy): the whole dark sector", rival)
        self.assertIn("<b>95%</b></td>", rival)                    # the number alone; what it consists of is in the tooltip
        self.assertIn("1 of these carries no share of the energy", rival)
        self.assertIn("invokes nothing that has not been observed directly", line_of(self.summary, "told-more-knows-less"))
        self.assertIn("does not say what it invokes", line_of(self.summary, "status-quo"))     # not filled in is not zero
        # 'reads own text' is shown only when the check found that answers changed; a flag from a scan alone is no finding.
        self.assertNotIn("reads own text", line_of(self.summary, "told-more-knows-less"))
        checked = board_with_distinct()
        next(row for row in checked["theories"] if row["theory"] == "told-more-knows-less")["skeleton_check"] = {"different": ["atomic/hydrogen"], "status": "1 answer changed"}
        self.assertIn("reads own text", line_of(table(html.render(checked), "summary"), "told-more-knows-less"))
        # A row that shows a lender's cosmology inherits the lender's dark sector, and the cell says through whom (reviewer N5).
        board = board_with_distinct()
        rows = {row["theory"]: row for row in board["theories"]}
        rows["told-more-knows-less"].update(unseen_share=0.95, unseen_share_declared=0.0, invokes_inherited=[{"through": "status-quo", "share_of_cosmic_energy": 0.95}])
        line = line_of(table(html.render(board), "summary"), "told-more-knows-less")
        self.assertIn("<b>95%</b><small>(through status-quo)</small>", line)
        self.assertIn("inherited: the row shows answers of status-quo (95% of the cosmic energy unseen)", line)
        self.assertIn("the row itself declares 0%", line)

    def test_badges_are_computed_by_their_rules(self):
        awards = {title: (who, rule) for title, who, rule in html.badges(self.data, html.ordered_theories(self.data, self.tally), self.tally)}
        self.assertIn("<b>status-quo</b>", awards["Least likely to get you fired if you pretend to believe it"][0])
        self.assertIn("</b>: 1 of 2", awards["Least likely to get you fired if you pretend to believe it"][0])
        self.assertIn("<b>status-quo</b>: 200 kbit", awards["Hardest to explain at a cocktail party"][0])
        self.assertIn("Runner-up:", awards["Hardest to explain at a cocktail party"][1])
        self.assertIn("<b>status-quo</b>, <b>general-relativity</b>", awards["Least likely to get you fired if you pretend to believe it"][0])
        self.assertNotIn("Runner-up", awards["Least likely to get you fired if you pretend to believe it"][1])      # a tie: no runner-up
        self.assertIn("nobody yet", awards["Easiest to explain at a cocktail party"][0])      # nobody is three high on the chart
        self.assertIn("<b>lean-rival</b>: declines 1 evals", awards["Most reasons given for not answering"][0])
        self.assertIn("light-hearted", self.page)
        self.assertIn("cannot win a badge marked “published rows only”", self.page)
        # A badge that reads stances or invokes is awarded among the theories that have stated them; how many have not is under it.
        self.assertIn('<b>lean-rival</b>: faster-than-light signals allowed, 11 spacetime dimensions<span class="unsaid">(2 theories have not stated their stances)</span>',
                      awards["Most science fiction"][0])
        self.assertIn("<b>lean-rival</b>: 95%", awards["Needs the most unseen universe"][0])
        self.assertIn('<span class="unsaid">(2 theories have not said what they invoke)</span>', awards["Needs the most unseen universe"][0])
        for who, rule in awards.values():
            self.assertNotIn("provisional", who + rule)
            self.assertLess(len(rule.split(" Runner-up")[0].split(" The winner was built")[0]), 125)     # one line each
        full = board_with_distinct()
        for row in full["theories"]:
            row.setdefault("stances", {"faster_than_light_signals": "forbidden", "spacetime_dimensions": 4})
            row["stances"] = row["stances"] or {"faster_than_light_signals": "forbidden", "spacetime_dimensions": 4}
            if row.get("unseen_share") is None:
                row.update(invokes=[{"what": "dark matter and dark energy", "share_of_cosmic_energy": 0.5}], unseen_share=0.5)
        tally = html.tallies(full)
        awards = {title: (who, rule) for title, who, rule in html.badges(full, html.ordered_theories(full, tally), tally)}
        self.assertIn("<b>lean-rival</b>: faster-than-light signals allowed, 11 spacetime dimensions", awards["Most science fiction"][0])
        self.assertIn("<b>told-more-knows-less</b>", awards["Least science fiction"][0])
        self.assertIn("<b>lean-rival</b>: 95%", awards["Needs the most unseen universe"][0])
        # A row built here cannot win a badge that reads as praise; when it wins another, the first row that was not built here is named.
        built = dict(full, theories=[dict(row, built_here=row["theory"] in ("lean-rival", "told-more-knows-less")) for row in full["theories"]])
        tally = html.tallies(built)
        awards = {title: (who, rule) for title, who, rule in html.badges(built, html.ordered_theories(built, tally), tally)}
        self.assertNotIn("lean-rival", awards["Most reasons given for not answering"][0])
        self.assertNotIn("told-more-knows-less", awards["Least science fiction"][0])
        self.assertIn("Published rows only.", awards["Least science fiction"][1])
        self.assertIn("<b>lean-rival</b> <small>(built here)</small>: 95%", awards["Needs the most unseen universe"][0])
        self.assertIn("The winner was built in this repository; the first row that was not: <b>status-quo</b>, 50%", awards["Needs the most unseen universe"][1])

    def test_stale_findings_are_not_shown(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "FINDINGS.md"
            path.write_text("# What this run shows (77 counted evals)\n\nWritten by hand after [the run](journal/0008.md).\n\n"
                            "- **Nothing is unified.** The status quo has " + chr(96) + "30 (+19 selected)" + chr(96) + ".\n", encoding="utf-8")
            fresh = html.findings(77, path)
            # the bold lead of a finding stays in view; the rest is folded behind 'more', closed by default (no script)
            self.assertIn('<li><b>Nothing is unified.</b> <details class="more"><summary>more</summary>The status quo has <code>30 (+19 selected)</code>.</details></li>', fresh)
            self.assertIn('<a href="journal/0008.md">the run</a>', fresh)
            self.assertEqual(html.findings(131, path), "")         # notes of another run: nothing of them is shown
            path.write_text("# What this run shows\n\n- **Session two's text.**\n", encoding="utf-8")
            self.assertEqual(html.findings(77, path), "")          # no number on the first line: not shown either
            # The box is never empty: in place of stale notes it prints sentences computed from the board, and says so.
            rows = html.ordered_theories(self.data, self.tally)
            box = html.findings_box(self.data, rows, self.tally, 2, path, Path(folder) / "no-history.jsonl")
            self.assertIn("Computed from this run (the hand-written findings are being rewritten)", box)
            self.assertNotIn("Session two", box)
            self.assertIn("<b>The status quo passes 1 of the 2 counted questions with an answer of its own that is not a constant</b>; "
                          "1 more was known beforehand (questions added by someone who already knew its answer).</li>", box)
            self.assertIn("No other theory has a firm pass of its own that differs from the status quo&#39;s answer.", box)
            self.assertIn("No theory passes something the status quo does not.", box)
            self.assertIn("<b>2 of the 2 other theories have no firm pass of their own.</b> 1 of them shows firm passes that are not its own: known beforehand, a constant, identical to the status quo&#39;s, borrowed or looked up (the most: <code>lean-rival</code> 1).", box)
            self.assertIn("those cells measure this repository&#39;s implementation", box)
            self.assertNotIn("Since the", box)
            # With notes of this run on file the box shows them and not the computed sentences.
            path.write_text("# What this run shows (2 counted evals)\n\n- **By hand.**\n- No bold part: the line stays whole.\n", encoding="utf-8")
            box = html.findings_box(self.data, rows, self.tally, 2, path, Path(folder) / "no-history.jsonl")
            self.assertIn("<li><b>By hand.</b></li><li>No bold part: the line stays whole.</li>", box)
            self.assertNotIn("Computed from this run", box)
        self.assertIn('<h2 id="h-findings">What this run shows</h2>', self.page)
        self.assertRegex(self.page.split('id="h-findings"', 1)[1].split("<h2", 1)[0], r"<li>")       # never the bare heading

    def test_what_is_new_and_when(self):
        # The time of the run is printed in UTC and in PST; what is new is counted against the last record written before this board.
        self.assertEqual(html._when("2026-12-16T04:39:39+0000"), "2026-12-16 04:39 UTC (2026-12-15 20:39 PST)")
        self.assertEqual(html._when("some day"), "some day")
        self.assertIn("Board built 2026-01-01 00:00 UTC (2025-12-31 16:00 PST)", self.page)
        with tempfile.TemporaryDirectory() as folder:
            history = Path(folder) / "history.jsonl"
            history.write_text('{"time": "2025-12-30T10:00:00+0000", "commit": "0000000", "evals": 1, "theories": {"status-quo": {}, "_noise": {}, "lib-x": {}}}\n'
                               '{"time": "2025-12-31T10:00:00+0000", "commit": "1111111", "evals": 2, "counted": 1, "packs": 1, "theories": {"status-quo": {}, "_noise": {}}}\n'
                               '{"time": "2026-01-01T00:00:00+0000", "commit": "abc1234", "evals": 4, "theories": {}}\n', encoding="utf-8")
            new = html.since_previous(self.data, history)           # the last line is this run's own record: not the previous run
            self.assertEqual("Since the previous recorded run (2025-12-31 10:00 UTC (2025-12-31 02:00 PST)): +2 evals, +1 counted evals, +3 theories, +2 packs.", new)

            history.write_text('{"time": "2025-12-30T10:00:00+0000", "commit": "0000000", "evals": 9, "theories": ["a", "b", "c", "d", "e"]}\n', encoding="utf-8")
            self.assertIn("−5 evals, −1 theories.", html.since_previous(self.data, history))     # what the record does not hold is left out
            self.assertEqual(html.since_previous(self.data, Path(folder) / "nothing.jsonl"), "")
            # A record less than two hours older than the board is a redraw of the same run, whatever its commit: the record
            # before it is the previous run, and only the numbers that record holds are printed.  No older record: nothing.
            redraw = '{"time": "2025-12-31T22:30:00+0000", "commit": "2222222", "evals": 4, "counted": 4, "packs": 2, "theories": {}}\n'
            history.write_text('{"time": "2025-12-31T10:00:00+0000", "commit": "0000000", "evals": 1, "theories": {"status-quo": {}}}\n' + redraw, encoding="utf-8")
            new = html.since_previous(self.data, history)
            self.assertTrue(new.startswith("Since the previous recorded run (2025-12-31 10:00 UTC (2025-12-31 02:00 PST)): +3 evals, "), new)
            self.assertNotIn("counted", new)
            self.assertNotIn("packs", new)
            history.write_text(redraw, encoding="utf-8")
            self.assertEqual(html.since_previous(self.data, history), "")

    def test_words_are_defined_where_first_used(self):
        gloss = self.page.split('<ul class="gloss cols">', 1)[1].split("</ul>", 1)[0]
        for word in ("Eval", "sectors", "Firm pass", "N + S", "Known beforehand", "Passes of its own", "part", "Firm passes of any kind", "Description length",
                     "Imported", "Closeness", "Out of scope", "Age", "Unseen share", "Stance", "Manifest", "Fixture", "Kinds"):
            self.assertIn(f"<b>{word}</b>", gloss)
        self.assertLess(self.page.index('<ul class="gloss cols">'), self.page.index("<svg"))
        self.assertLess(self.page.index("In one minute."), self.page.index('<ul class="gloss cols">'))
        # The definitions are one click away, closed, so that the findings and the charts come first; the count in the summary is right.
        self.assertIn(f'<details class="words"><summary>The words used on this page ({gloss.count("<li>")} entries)', self.page)
        self.assertLess(self.page.index("</details>"), self.page.index('id="h-charts"'))


if __name__ == "__main__":
    unittest.main()
