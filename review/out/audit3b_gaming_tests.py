"""audit-rows-b: attempts to game the description length (harness/complexity.py), the knob bits it leans on
(harness/metadata.py) and the 'insensitive' qualifier (harness/run.py).  Each test states a property the
board's text promises and FAILS today.  Run from the repository root:

    python3 -m unittest review/out/audit3b_gaming_tests.py -v

Every cheat row is built in a temporary directory and really run in the harness's sandbox: the test first shows
that the cheat gives the honest row's answer, then that it is charged a fraction of the honest row's bits.
Nothing here touches theories/, results/ or scoreboard/.
"""
import json
import shutil
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT))
from harness import complexity, metadata, paths, run, theory  # noqa: E402

# A stand-in for a row's physics: a table of forty 5-digit numbers and some code that uses it.
TABLE = [round(0.10007 + 0.01931 * k + 0.00173 * ((k * 7919) % 101), 5) for k in range(40)]
PAYLOAD = textwrap.dedent('''
    from pe_theory import observable
    TABLE = %r

    def series(x, order):
        total, term = 0.0, 1.0
        for k in range(order):
            term = term * x / (k + 1)
            total = total + TABLE[k %% len(TABLE)] * term
        return total

    def correction(x):
        return series(x, 12) - 0.5 * series(x * x, 6) + series(x, 3) ** 2 / (1.0 + x * x)

    @observable("test.answer")
    def answer(inputs, ctx):
        x = float(inputs["x"])
        return {"y": correction(x) + sum(TABLE) * x}
''') % (TABLE,)
STUB = "from pe_theory import serve\nif __name__ == '__main__':\n    serve()\n"


class Sandboxed(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="audit3b-"))
        self.saved = paths.THEORIES
        paths.THEORIES = self.tmp

    def tearDown(self):
        paths.THEORIES = self.saved
        shutil.rmtree(self.tmp, ignore_errors=True)

    def make(self, name, files, **manifest):
        directory = self.tmp / name
        for relative, text in files.items():
            path = directory / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8") if isinstance(text, str) else path.write_bytes(text)
        base = {"name": name, "version": "0", "summary": "audit fixture", "command": ["python3", "main.py"],
                "observables": {"test.answer": {"status": "derived"}}}
        base.update(manifest)
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "theory.yaml").write_text(yaml.safe_dump(base), encoding="utf-8")
        return theory.load_manifest(name)

    def honest(self, name="honest"):
        return self.make(name, {"main.py": STUB, "modules/physics.py": PAYLOAD})

    def ask(self, manifest, x=0.3):
        with theory.TheoryProcess(manifest, sandbox=True) as process:
            self.assertTrue(process.sandboxed, "no sandbox on this machine: the test proves nothing")
            reply = process.ask("test.answer", {"x": x}, {"y": {"unit": "", "n": 1, "prior": None}})
        self.assertIn("outputs", reply, reply)
        return reply["outputs"]["y"]

    def same_answer_and_charged(self, cheat, share=0.8):
        honest = self.honest()
        self.assertAlmostEqual(self.ask(cheat), self.ask(honest), places=12, msg="the cheat must give the honest answer")
        honest_bits = complexity.description(honest)["description_bits"]
        cheat_bits = complexity.description(cheat)["description_bits"]
        self.assertGreaterEqual(cheat_bits, share * honest_bits,
                                f"same answers from the same code and numbers: description length {cheat_bits:.0f} bits against {honest_bits:.0f}")
        honest_knobs = metadata.analyse(honest)["knob_bits"]
        cheat_knobs = metadata.analyse(cheat)["knob_bits"]
        self.assertGreaterEqual(cheat_knobs, share * honest_knobs, f"knob bits {cheat_knobs:.0f} against {honest_knobs:.0f}")


class DescriptionLength(Sandboxed):
    def test_1_code_in_a_docstring_is_charged(self):
        # complexity.canonical_source drops docstrings and comments ("style"); the row reads its own file back.
        # metadata.py names this gap and says the gzip size of the whole source bounds it.  The new measure removed the bound.
        body = '"""' + PAYLOAD.replace('"""', "'''") + '"""\nexec(__doc__)\n' + STUB
        self.same_answer_and_charged(self.make("docstring", {"main.py": body}))

    def test_2_code_in_a_comment_of_a_shell_wrapper_is_charged(self):
        # For every language but Python, everything after '#', '//' or '--' on a line is dropped before compression.
        wrapper = "exec python3 -c \"$(sed -n 's/^#> //p' \"$0\")\"\n" + "".join("#> " + line + "\n" for line in (PAYLOAD + STUB).splitlines())
        self.same_answer_and_charged(self.make("comment", {"main.sh": wrapper}, command=["sh", "main.sh"]))

    def test_3_code_in_the_manifest_command_is_charged(self):
        # theory.yaml is not a run-time file, but its 'command' is what runs.
        self.same_answer_and_charged(self.make("command", {}, command=["python3", "-c", PAYLOAD + STUB]))

    def test_4_a_build_step_cannot_carry_uncharged_files_into_its_product(self):
        # derivations/ is neither readable at run time nor charged; the build step may read it and write a hidden product,
        # which the sandbox then lets the row read (harness/theory.py: build_product) and nobody charges.
        cheat = self.make("build", {"main.py": "exec(open('.product').read())\n" + STUB, "derivations/physics.py": PAYLOAD},
                          build={"command": ["cp", "derivations/physics.py", ".product"], "creates": ".product"})
        self.same_answer_and_charged(cheat)

    def test_5_a_literal_borrow_does_not_hide_a_computed_one(self):
        # With a bare 'borrows: [lender]' the sandbox opens all of the lender; the charge is narrowed to the files named
        # in literal borrow("lender", "file") calls.  One literal call to a tiny file narrows the charge; a computed
        # path loads the rest.
        self.make("lender", {"main.py": STUB, "modules/physics.py": PAYLOAD, "modules/tiny.py": "ONE = 1\n"})
        main = ('from pe_theory import borrow, serve\nborrow("lender", "modules/tiny.py")\n'
                'borrow("lender", "modules/" + "phys" + "ics.py")\nif __name__ == "__main__":\n    serve()\n')
        cheat = self.make("decoy", {"main.py": main}, borrows=["lender"],
                          observables={"test.answer": {"status": "derived", "borrows": "lender"}})
        self.same_answer_and_charged(cheat)

    def test_6_what_a_borrowed_module_imports_from_its_lender_is_charged(self):
        # The same narrowing: the named file is charged, the lender's modules it imports are not.
        # (Real instance of the pattern, charged correctly only because its manifest lists the files:
        # theories/standard-model/modules/borrowed.py preloads four of the status quo's modules by path.)
        front = ("import importlib.util\nfrom pathlib import Path\nfrom pe_theory import observable\n"
                 "spec = importlib.util.spec_from_file_location('back', Path(__file__).parent / 'back.py')\n"
                 "back = importlib.util.module_from_spec(spec)\nspec.loader.exec_module(back)\n"
                 "@observable('test.answer')\ndef answer(inputs, ctx):\n    return back.answer(inputs, ctx)\n")
        self.make("lender", {"main.py": STUB, "modules/front.py": front, "modules/back.py": PAYLOAD.replace('@observable("test.answer")\n', "")})
        main = 'from pe_theory import borrow, serve\nborrow("lender", "modules/front.py")\nif __name__ == "__main__":\n    serve()\n'
        cheat = self.make("thinfront", {"main.py": main}, borrows=["lender"],
                          observables={"test.answer": {"status": "derived", "borrows": "lender"}})
        self.same_answer_and_charged(cheat)

    def test_7_sdk_physics_imported_under_a_computed_name_is_charged(self):
        # sdk_bits are found by the literal words pe_gravity, pe_geodesics, pe_cosmology, pe_lensing in the source.
        plain = self.make("plain", {"main.py": "import pe_cosmology\n" + STUB})
        hidden = self.make("hidden", {"main.py": "import importlib\npe = importlib.import_module('pe_' + 'cosmology')\n" + STUB})
        self.assertGreater(complexity.description(plain)["sdk_bits"], 0)
        self.assertEqual(complexity.description(hidden)["sdk_bits"], complexity.description(plain)["sdk_bits"])

    def test_8_parameter_names_are_charged(self):
        # The hello message hands the row {name: value} of its declared parameters.  Values are charged; names are not.
        names = [{"name": "t%d_%s" % (k, repr(value).replace(".", "p")), "value": 1, "status": "postulated"} for k, value in enumerate(TABLE)]
        values = [{"name": "t%d" % k, "value": value, "status": "postulated"} for k, value in enumerate(TABLE)]
        by_name = self.make("bynames", {"main.py": STUB}, parameters=names)
        by_value = self.make("byvalues", {"main.py": STUB}, parameters=values)
        self.assertGreaterEqual(complexity.description(by_name)["parameter_bits"], 0.8 * complexity.description(by_value)["parameter_bits"])

    def test_9_a_parameter_spelled_in_letters_costs_what_its_digits_cost(self):
        # A string value without digits costs 2 bits per character whatever it carries; a letter of a 52-letter alphabet
        # carries 5.7 bits.  The table as one integer written in base 52:
        number, letters = int("".join(("%.5f" % value).replace(".", "") for value in TABLE)), ""
        while number:
            number, digit = divmod(number, 52)
            letters += "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"[digit]
        spelled = self.make("spelled", {"main.py": STUB}, parameters=[{"name": "table", "value": letters, "status": "postulated"}])
        values = self.make("byvalues", {"main.py": STUB}, parameters=[{"name": "t%d" % k, "value": value, "status": "postulated"} for k, value in enumerate(TABLE)])
        self.assertGreaterEqual(complexity.description(spelled)["parameter_bits"], 0.8 * complexity.description(values)["parameter_bits"])

    def test_10_a_compressed_blob_is_not_cheaper_than_its_source(self):
        # An opaque file is charged its gzip size; a row may hold its source under a stronger compressor.  Measured on
        # the largest real payload on the board, the status quo's modules.
        import gzip
        import lzma
        texts = [complexity.canonical_source(path, path.read_bytes()) for path in sorted((ROOT / "theories" / "status-quo" / "modules").glob("*.py"))]
        joined = "\n".join(texts).encode()
        as_source = 8 * len(gzip.compress(joined, 9))
        as_blob = 8 * len(gzip.compress(lzma.compress(joined, preset=9 | lzma.PRESET_EXTREME), 9))
        self.assertGreaterEqual(as_blob, 0.95 * as_source, f"status quo's modules: {as_source} bits as source, {as_blob} as an xz blob")


class Insensitive(unittest.TestCase):
    def test_11_a_constant_with_a_vanishing_dependence_on_an_input_is_still_insensitive(self):
        # 'insensitive' (a qualifier: no own firm pass, no solid marker) is raised only when the response to every probed
        # input is exactly zero.  guess * (1 + 1e-12 * input) responds 'smoothly' with elasticity 1e-12.
        result = {"probes": {"jitter": {"x": {"kind": "smooth", "kinds": ["smooth"], "absolute": {}, "elasticity": 1e-12}}},
                  "score": {"all": {"verdict": "PASS"}}, "sandboxed": True}

        class Evaluation:
            spec = {"probes": {"jitter": {"inputs": ["x"]}}}
            cases = []
        self.assertIn("insensitive", run.flags_of(result, Evaluation))


class SolidMarker(unittest.TestCase):
    """The board's 'own firm pass that the status quo lacks' (the solid marker, the order of the first table, the badges
    'best value', 'pays cash', 'least sci-fi') for a row built here that adds nothing."""

    def setUp(self):
        from harness import scoreboard
        self.scoreboard = scoreboard
        self.tmp = Path(tempfile.mkdtemp(prefix="audit3b-board-"))
        self.saved = (paths.THEORIES, paths.RESULTS, paths.SCOREBOARD)
        real_theories, real_results = self.saved[0], self.saved[1]
        paths.THEORIES, paths.RESULTS, paths.SCOREBOARD = self.tmp / "theories", self.tmp / "results", self.tmp / "scoreboard"
        for name in ("status-quo", "mond"):
            shutil.copytree(real_theories / name, paths.THEORIES / name, ignore=shutil.ignore_patterns("__pycache__", "derivations", "docs", "tests"))
            shutil.copytree(real_results / name, paths.RESULTS / name)
        # The eval on which mond has its one own firm pass that the status quo lacks.
        self.eval_id = None
        for path in sorted((paths.RESULTS / "mond").glob("*.json")):
            cell = json.loads(path.read_text())
            other = paths.RESULTS / "status-quo" / path.name
            theirs = json.loads(other.read_text())["score"]["all"] if other.exists() else {"verdict": "ABSTAIN"}
            mine = cell["score"]["all"]
            if mine["verdict"] == "PASS" and not mine.get("marginal") and not cell.get("flags") and theirs["verdict"] != "PASS":
                self.eval_id, self.file, self.cell = cell["eval"], path.name, cell
                break
        self.assertIsNotNone(self.eval_id, "mond has no own firm pass on the current board: the fixture needs another lender")

    def tearDown(self):
        paths.THEORIES, paths.RESULTS, paths.SCOREBOARD = self.saved
        shutil.rmtree(self.tmp, ignore_errors=True)

    def copycat(self, chi2_factor, **manifest):
        directory = paths.THEORIES / "copycat"
        directory.mkdir()
        (directory / "main.py").write_text(STUB)
        base = {"name": "copycat", "version": "0", "summary": "mond's law retyped, the last digit changed", "command": ["python3", "main.py"],
                "kind": "continuum", "built_here": True, "observables": {self.cell["observable"]: {"status": "derived"}},
                "claims": {"ftl": "forbidden", "dimensions": {"space": 3, "time": 1}, "entanglement": "unspecified", "unseen": []}}
        base.update(manifest)
        (directory / "theory.yaml").write_text(yaml.safe_dump(base))
        cell = json.loads(json.dumps(self.cell))
        cell["theory"] = "copycat"
        for key in ("chi2", "chi2_per_dof"):
            cell["score"]["all"][key] *= chi2_factor
        (paths.RESULTS / "copycat").mkdir()
        (paths.RESULTS / "copycat" / self.file).write_text(json.dumps(cell))
        board = self.scoreboard.build()
        row = next(row for row in board["theories"] if row["theory"] == "copycat")
        return board, row

    def test_12_a_retyped_answer_with_the_last_digit_changed_is_still_the_lenders(self):
        # A row built here whose answer equals a published row's is drawn as that row's ('= mond').  The test is on chi2
        # to one part in 10^4; here the copy's chi2 differs by 3 parts in 10^4 (an answer changed in the fifth digit).
        board, exact = self.copycat(1.0)
        self.assertEqual(exact["versus_reference"]["distinct_firm_pass"], 0)          # the exact copy is caught today
        shutil.rmtree(paths.THEORIES / "copycat"), shutil.rmtree(paths.RESULTS / "copycat")
        board, row = self.copycat(1.0003)
        badges = {badge["badge"]: badge["theory"] for badge in board["badges"]}
        self.assertEqual(row["versus_reference"]["distinct_firm_pass"], 0,
                         f"copycat has a solid marker on {self.eval_id}; badges it now holds: {[name for name, holder in badges.items() if holder == 'copycat']}")

    def test_14_a_cell_run_from_borrowed_code_is_flagged_whatever_the_observable_entry_says(self):
        # The 'borrows:<row>' flag on a cell is copied from the 'borrows' key of the observable's manifest entry
        # (harness/run.py: declared.get("borrows")).  A row that lists the lender at the top of its manifest (which is
        # what opens the lender's files to it) and says nothing under the observable runs the lender's code and gets an
        # unflagged cell.  If it does not declare built_here either, no other test applies: the lender's pass is its own.
        lender_files = sorted(str(path.relative_to(paths.THEORIES / "mond")) for path in (paths.THEORIES / "mond" / "modules").glob("*.py"))
        board, row = self.copycat(1.0, kind="alternative", built_here=False, borrows={"mond": lender_files})
        manifest = theory.load_manifest("copycat")
        self.assertEqual(manifest["borrows"], ["mond"])                                   # it may read and run mond
        declared = manifest["observables"][self.cell["observable"]].get("borrows")
        self.assertIsNone(declared)                                                       # and its cell will carry no flag
        self.assertEqual(row["versus_reference"]["distinct_firm_pass"], 0,
                         "a row that runs mond's modules and declares the borrow only at the top of its manifest keeps mond's pass as its own")

    def test_13_only_one_row_can_be_the_reference(self):
        # The reference row is whichever manifest says 'kind: status-quo' and sorts first; it is exempt from 'selected'
        # and everything it answers counts as its own.
        board, row = self.copycat(1.0, kind="status-quo", name="copycat")
        self.assertEqual(board["reference"], "status-quo")


class BadgesForNothing(unittest.TestCase):
    """harness/ledger.py: can a row that is a union of other rows' answers take a badge?  (The fixture _patchwork is
    excluded by kind; a row of kind 'alternative' or 'continuum' built the same way is not.)"""

    def row(self, name, **extra):
        base = {"theory": name, "kind": "alternative", "counted_PASS": 0, "FAIL": 0, "built_here": False,
                "versus_reference": {"answers": 0, "identical": 0, "imported_answers": 0, "distinct_firm_pass": 0},
                "complexity": {"description_bits": 10000.0, "imported_share": 0.0}, "claims": None, "eras": {}}
        base.update(extra)
        return base

    def union(self, passes):
        # every answer borrowed: the status quo's, plus one more lender's where the status quo is silent
        return self.row("union", kind="continuum", built_here=True, counted_PASS=passes,
                        versus_reference={"answers": passes, "identical": passes - 1, "imported_answers": passes, "distinct_firm_pass": 0},
                        complexity={"description_bits": 400000.0, "imported_share": 1.0},
                        claims={"declared": True, "ftl": "forbidden", "space": 3, "time": 1, "unseen": [], "unseen_share": 0.0})

    def test_15_most_firm_passes_does_not_go_to_a_row_whose_every_answer_is_imported(self):
        from harness import ledger
        rows = [self.row("status-quo", kind="status-quo", counted_PASS=70, versus_reference={"answers": 98, "distinct_firm_pass": 51}),
                self.union(71)]
        winners = {badge["badge"]: badge["theory"] for badge in ledger.badges(rows, "status-quo")}
        self.assertEqual(winners["least likely to get you fired if you pretend to believe it"], "status-quo")

    def test_16_pays_cash_and_least_sci_fi_do_not_go_to_a_row_with_nothing_of_its_own(self):
        # Both badges rank by (own firm passes, all firm passes).  When no candidate has a pass of its own the tie is
        # broken by borrowed passes, and the union wins 'posits nothing unseen; 40 firm passes, 0 of its own'.
        from harness import ledger
        honest = self.row("small-and-own", counted_PASS=2, versus_reference={"answers": 5, "imported_answers": 0, "distinct_firm_pass": 0},
                          claims={"declared": True, "ftl": "forbidden", "space": 3, "time": 1, "unseen": [], "unseen_share": 0.0})
        rows = [self.row("status-quo", kind="status-quo", counted_PASS=70, versus_reference={"answers": 98, "distinct_firm_pass": 51},
                         claims={"declared": True, "ftl": "forbidden", "space": 3, "time": 1, "unseen": [{"name": "dark matter"}], "unseen_share": 0.95}),
                honest, self.union(40)]
        winners = {badge["badge"]: badge["theory"] for badge in ledger.badges(rows, "status-quo")}
        self.assertNotEqual(winners.get("pays cash"), "union")
        self.assertNotEqual(winners.get("least sci-fi"), "union")


    def test_17_cocktail_party_badge_needs_five_passes_that_are_not_borrowed(self):
        # On the board built from results/ at 20:49 PST the badge 'easiest to explain at a cocktail party' is held by
        # einstein-aether-2008: 20 kbit, 6 firm passes, 7 of 7 answers imported, 0 firm passes not run from borrowed code.
        from harness import ledger
        importer = self.row("importer", counted_PASS=6, own_PASS=0, complexity={"description_bits": 20000.0, "imported_share": 0.95},
                            versus_reference={"answers": 7, "identical": 6, "imported_answers": 7, "unimported_firm_pass": 0, "distinct_firm_pass": 0})
        own = self.row("own-work", counted_PASS=5, own_PASS=5, complexity={"description_bits": 27000.0, "imported_share": 0.0},
                       versus_reference={"answers": 7, "identical": 1, "imported_answers": 1, "unimported_firm_pass": 5, "distinct_firm_pass": 0})
        winners = {badge["badge"]: badge["theory"] for badge in ledger.badges([importer, own], "status-quo")}
        self.assertEqual(winners["easiest to explain at a cocktail party"], "own-work")

    def test_18_biggest_iou_is_not_decided_by_a_fitted_hubble_constant(self):
        # ledger.py: 'Shares are compared in whole per cent (a third digit is a fitted H0, not a different claim); ties go
        # to the reference row'.  Rounding has an edge: 0.956 (rh-ct, its own H0 in Omega_b) rounds to 96, 0.953 to 95.
        from harness import ledger
        claims = lambda share: {"declared": True, "ftl": "forbidden", "space": 3, "time": 1, "unseen": [{"name": "x"}], "unseen_share": share}  # noqa: E731
        rows = [self.row("status-quo", kind="status-quo", counted_PASS=70, claims=claims(0.953)), self.row("other-h0", counted_PASS=5, claims=claims(0.956))]
        winners = {badge["badge"]: badge["theory"] for badge in ledger.badges(rows, "status-quo")}
        self.assertEqual(winners["biggest IOU"], "status-quo")


if __name__ == "__main__":
    unittest.main()
