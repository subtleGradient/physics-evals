"""The page in the repository root.  Run:  python3 -m unittest tests.test_html"""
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
        self.assertIn("<small><i>=</i>0.7σ</small>", mercury)
        self.assertIn('<td class="nh f"', mercury)
        self.assertIn('<td class="r"', mercury)                  # _noise, partial
        self.assertIn("20.0σ", self.row("hydrogen"))             # few numbers: the sigma is written in the cell
        self.assertIn('class="ev unc"', self.row("mercury-again<small>not counted</small>"))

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
        # No description length: the charts fall back on the bits told.  No 'own_code': a borrowed answer is read from its flag.
        board = tiny_board()
        tally = html.tallies(board)
        self.assertEqual((tally["status-quo"]["own_firm"], tally["lean-rival"]["own_firm"], tally["lean-rival"]["firm"]), (1, 0, 1))
        rows = html.ordered_theories(board, tally)
        own = lambda row: float(tally[row["theory"]]["own_firm"])       # noqa: E731
        self.assertEqual([row["theory"] for row in html.frontier(rows, own, "status-quo")], ["status-quo"])
        self.assertIn("<svg", self.page)
        self.assertIn("Frontier (no real theory is both shorter and passes more): status-quo.", self.page)
        self.assertIn("Own is not the same as new", self.page)
        self.assertNotIn('id="stances"', self.page)                # nobody states a stance: no empty table

    def test_shown_but_not_counted_is_tallied_apart(self):
        # gravity/mercury-again is shown, not counted: the status quo answers it (a marginal pass, so no firm pass).
        quo = line_of(self.packs, "status-quo")
        self.assertIn('<small class="nc">not counted 0/1</small>', quo)
        self.assertIn("1/1", quo)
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
    rows["lean-rival"].update(description_bits=30000.0, metadata={"own_code_bits": 2000.0, "borrowed_code_bits": 27000.0}, sector_breadth=0.5,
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

    def test_selected_passes_are_printed_apart(self):
        # The status quo has two firm passes, one on an eval whose author knew the answer: '1 (+1 selected)', never '2'.
        self.assertEqual((self.tally["status-quo"]["firm"], self.tally["status-quo"]["selected"]), (1, 1))
        self.assertEqual((self.tally["status-quo"]["own_firm"], self.tally["status-quo"]["own_selected"]), (1, 1))
        quo = line_of(self.summary, "status-quo")
        self.assertEqual(quo.count('<b>1</b><span class="of">/2</span> <span class="sel">(+1 selected)</span>'), 2)   # own code; all
        self.assertIn("The status quo has 1 (+1 selected).", self.page)
        self.assertIn("+1 selected</text>", self.page)             # the whisker on the chart says what it is
        self.assertIn("1/1 (+1)", line_of(self.packs, "status-quo").replace("0/1 (+1)", "1/1 (+1)"))
        self.assertIn("0/1 (+1)", line_of(self.packs, "status-quo"))            # atomic: no counted pass, one selected
        self.assertIn("<small>+1 sel.</small>", quo)               # and the era cell of that eval
        hydrogen = next(line for line in self.board.splitlines() if ">hydrogen</th>" in line)
        self.assertIn('<td class="p k" title="status-quo', hydrogen)           # the cell carries the mark
        self.assertIn("SELECTED: the author of this eval knew this answer", hydrogen)

    def test_a_row_that_imports_is_charged_and_not_credited(self):
        # lean-rival: 30 kbit of which 27 borrowed; its one firm pass is the status quo's answer run from borrowed code.
        self.assertEqual((self.tally["lean-rival"]["own_firm"], self.tally["lean-rival"]["firm"]), (0, 1))
        rows = html.ordered_theories(self.data, self.tally)
        own = lambda row: float(self.tally[row["theory"]]["own_firm"])      # noqa: E731
        self.assertEqual([row["theory"] for row in html.frontier(rows, own, "status-quo")], ["status-quo"])
        self.assertEqual([row["theory"] for row in html.frontier(rows, lambda row: html.adds(row, "status-quo"), "status-quo", with_reference=False)], [])
        rival = line_of(self.summary, "lean-rival")
        self.assertIn('<td data-v="0" class="ps own"><b>0</b><span class="of">/2</span></td><td data-v="1" class="ps"><b>1</b>', rival)
        self.assertIn("<b>30.0</b><small>90% borrowed</small>", rival)
        self.assertIn("own code 2.0 kbit + borrowed code 27.0 kbit (charged in full)", rival)
        self.assertIn("<small>420 B ran, 1 sector</small>", rival)                # one sector: nothing to share, and it says so
        self.assertIn(">90%</td>", rival)                                         # imported share
        quo = line_of(self.summary, "status-quo")
        self.assertIn("<b>10%</b><small>of 12.6 kB run</small>", quo)             # lines shared between sectors, with the executed bytes
        self.assertIn("not a measure of the idea", quo)
        self.assertNotIn("unification", self.summary.lower())
        self.assertIn("Elegance", self.page)
        self.assertLess(self.page.index("<h3>Elegance</h3>"), self.page.index("<h3>Beyond the status quo</h3>"))
        self.assertIn("status-quo (the baseline)", self.page)

    def test_headline_closeness_is_the_mean_over_sectors(self):
        self.assertIn("<b>90.0%</b>", line_of(self.packs, "status-quo"))
        self.assertIn('title="gravitation 100%; quantum 80%"', line_of(self.packs, "status-quo"))
        head = self.packs.split("</thead>", 1)[0]
        self.assertLess(head.index('class="sec">gravitation<'), head.index('class="sec">quantum<'))
        self.assertLess(head.index(">gravity "), head.index(">atomic "))          # the packs stand under their sectors, in that order
        self.assertIn("none</td>", line_of(self.packs, "general-relativity"))
        self.assertNotIn('class="dif"', line_of(self.packs, "status-quo"))

    def test_preview_pack_is_shown_and_not_counted(self):
        self.assertEqual(html.counted_packs(dict(self.data, packs=["atomic", "gravity", "matter"])), ["atomic", "gravity"])
        self.assertIn('class="pkh pv"', self.packs)
        self.assertIn('<td class="pk pv" data-v="1"', line_of(self.packs, "status-quo"))
        self.assertIn("not counted 1/1", line_of(self.packs, "status-quo"))
        self.assertIn('<tr class="pack preview" id="pack-matter">', self.board)
        self.assertIn("preview: no eval of this pack is counted", self.board)

    def test_badge_for_an_answer_that_is_not_its_own(self):
        hydrogen = next(line for line in self.board.splitlines() if ">hydrogen</th>" in line)
        self.assertIn("= not its own: = bohr; same calculation as bohr (declared)", hydrogen)
        self.assertRegex(hydrogen, r'<td class="nh t s" title="told-more-knows-less[^>]*>40<small><i>=</i>')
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
        # The era cells of the first table: firm passes out of the counted evals of that age.
        quo = line_of(self.summary, "status-quo")
        self.assertIn('1<span class="of">/1</span></td>', quo)     # newton: mercury
        self.assertIn('0<span class="of">/1</span><small>+1 sel.</small>', quo)      # einstein: hydrogen, selected
        self.assertIn('<b class="eq">=</b>', line_of(self.summary, "lean-rival"))     # its newton cell holds only the status quo's answer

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

    def test_unseen_share(self):
        rival = line_of(self.summary, "lean-rival")
        self.assertIn("<b>95%</b>", rival)
        self.assertIn("a medium (95% of the cosmic energy): the whole dark sector", rival)
        self.assertIn('<span class="of"> +1</span>', rival)        # the extra dimensions carry no share of the energy
        self.assertIn("invokes nothing that has not been observed directly", line_of(self.summary, "told-more-knows-less"))
        self.assertIn("does not say what it invokes", line_of(self.summary, "status-quo"))     # not filled in is not zero
        self.assertIn("reads own text", line_of(self.summary, "told-more-knows-less"))

    def test_badges_are_computed_by_their_rules(self):
        awards = {title: (who, rule) for title, who, rule in html.badges(self.data, html.ordered_theories(self.data, self.tally), self.tally)}
        self.assertIn("<b>status-quo</b>", awards["Least likely to get you fired if you pretend to believe it"][0])
        self.assertIn("1 (+1 selected) of 2", awards["Least likely to get you fired if you pretend to believe it"][0])
        self.assertIn("<b>lean-rival</b>: faster-than-light signals allowed, 11 spacetime dimensions", awards["Most science fiction"][0])
        self.assertIn("<b>told-more-knows-less</b>", awards["Least science fiction"][0])
        self.assertIn("<b>lean-rival</b>: 95%", awards["Needs the most unseen universe"][0])
        self.assertIn("<b>status-quo</b>: 200 kbit", awards["Hardest to explain at a cocktail party"][0])
        self.assertIn("nobody yet", awards["Easiest to explain at a cocktail party"][0])      # nobody has three firm passes of its own
        self.assertIn("<b>lean-rival</b>: declines 1 evals", awards["Most honest about its limits"][0])
        self.assertIn("light-hearted", self.page)
        # A badge won by a row built here names the first row that was not.
        built = dict(self.data, theories=[dict(row, built_here=row["theory"] == "lean-rival") for row in self.data["theories"]])
        tally = html.tallies(built)
        awards = {title: (who, rule) for title, who, rule in html.badges(built, html.ordered_theories(built, tally), tally)}
        self.assertIn("(built here)", awards["Needs the most unseen universe"][0])
        self.assertIn("Every candidate was built in this repository", awards["Needs the most unseen universe"][1])
        self.assertIn("the first row that was not: <b>told-more-knows-less</b>", awards["Most science fiction"][1].replace("Every candidate was built in this repository.", "the first row that was not: <b>told-more-knows-less</b>"))

    def test_words_are_defined_where_first_used(self):
        gloss = self.page.split('<ul class="gloss">', 1)[1].split("</ul>", 1)[0]
        for word in ("Eval", "sectors", "Firm pass", "N (+S selected)", "Own code", "Description length", "Lines shared between sectors",
                     "Imported share", "Closeness", "Out of scope", "Era", "Unseen share", "Stance", "Fixture", "Kinds"):
            self.assertIn(f"<b>{word}</b>", gloss)
        self.assertLess(self.page.index('<ul class="gloss">'), self.page.index("<svg"))


if __name__ == "__main__":
    unittest.main()
