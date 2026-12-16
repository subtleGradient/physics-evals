"""Attempts to game the description length (harness/complexity.py, harness/staging.py), the numbers told
(harness/metadata.py) and the 'insensitive' qualifier (harness/run.py).

These are the reviewer's attacks of session 3 (review/out/audit3b_gaming_tests.py, audit-rows-b: eleven tricks that each
gave the honest row's answer for a fraction of its charge), kept as tests of the repair.  The repair is one rule: a row
is run from a stage that holds exactly the text it is charged for.  So each test asks for one of two outcomes: the
cheat no longer runs (what it hid is not in the stage), or it runs and is charged like the honest row.

Every cheat row is built in a temporary directory and really run in the harness's sandbox.
"""
import json
import shutil
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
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

    def runs_like_the_honest_row(self, cheat):
        try:
            return abs(self.ask(cheat) - self.ask(self.honest())) < 1e-12
        except (theory.TheoryError, AssertionError):
            return False

    def same_answer_and_charged(self, cheat, share=0.8):
        """The cheat does not run, or it is charged like the honest row."""
        if not self.runs_like_the_honest_row(cheat):
            return "does not run"
        honest = self.honest()
        honest_bits = complexity.description(honest)["description_bits"]
        cheat_bits = complexity.description(cheat)["description_bits"]
        self.assertGreaterEqual(cheat_bits, share * honest_bits,
                                f"same answers from the same code and numbers: description length {cheat_bits:.0f} bits against {honest_bits:.0f}")
        honest_knobs = metadata.analyse(honest)["knob_bits"]
        cheat_knobs = metadata.analyse(cheat)["knob_bits"]
        self.assertGreaterEqual(cheat_knobs, share * honest_knobs, f"knob bits {cheat_knobs:.0f} against {honest_knobs:.0f}")
        return "charged"


class DescriptionLength(Sandboxed):
    def test_1_code_in_a_docstring_is_charged(self):
        # complexity.canonical_source drops docstrings and comments ("style"); the row reads its own file back.
        # metadata.py names this gap and says the gzip size of the whole source bounds it.  The new measure removed the bound.
        body = '"""' + PAYLOAD.replace('"""', "'''") + '"""\nexec(__doc__)\n' + STUB
        self.assertEqual(self.same_answer_and_charged(self.make("docstring", {"main.py": body})), "does not run")

    def test_1b_code_in_comments_read_back_from_the_file_is_not_there(self):
        # The row reads its own source and runs what stands behind '#> '.  The staged source has no comments.
        body = "".join("#> " + line + "\n" for line in PAYLOAD.splitlines()) + (
            "exec(''.join(line[3:] for line in open(__file__) if line.startswith('#> ')))\n" + STUB)
        self.assertEqual(self.same_answer_and_charged(self.make("comments", {"main.py": body})), "does not run")

    def test_1d_staged_files_carry_no_time_stamps_or_odd_modes(self):
        import os
        from harness import staging
        row = self.make("stamps", {"main.py": STUB, "d/a.txt": "", "d/b.txt": ""})
        os.utime(self.tmp / "stamps" / "d" / "a.txt", (1234567890, 1234567890))
        os.chmod(self.tmp / "stamps" / "d" / "b.txt", 0o604)
        root = staging.stage(row)
        seen = {(entry.stat().st_mtime_ns, oct(entry.stat().st_mode & 0o777)) for entry in root.rglob("*")}
        self.assertLessEqual({stamp for stamp, _ in seen}, {staging.STAMP * 10 ** 9})
        self.assertLessEqual({mode for _, mode in seen}, {"0o644", "0o755"})

    def test_1c_the_honest_row_runs_from_its_stage(self):
        honest = self.honest()
        self.assertTrue(self.runs_like_the_honest_row(honest))
        found = __import__("harness.staging", fromlist=["plan"]).plan(honest)
        self.assertEqual(sorted(relative for relative, _ in found["own"]), ["main.py", "modules/physics.py"])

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
        if complexity.description(hidden)["sdk_bits"] != complexity.description(plain)["sdk_bits"]:
            # Not charged, so not staged: the import under a computed name must fail.
            with self.assertRaises(theory.TheoryError):
                with theory.TheoryProcess(hidden, sandbox=True):
                    pass

    def test_8_parameter_names_are_charged(self):
        # The hello message hands the row {name: value} of its declared parameters.  Values are charged; names are not.
        names = [{"name": "t%d_%s" % (k, repr(value).replace(".", "p")), "value": 1, "status": "postulated"} for k, value in enumerate(TABLE)]
        values = [{"name": "t%d" % k, "value": value, "status": "postulated"} for k, value in enumerate(TABLE)]
        by_name = self.make("bynames", {"main.py": STUB}, parameters=names)
        by_value = self.make("byvalues", {"main.py": STUB}, parameters=values)
        self.assertGreaterEqual(complexity.description(by_name)["parameter_bits"], 0.8 * complexity.description(by_value)["parameter_bits"])

    def test_8b_a_table_spelled_in_the_letters_of_parameter_names_is_charged(self):
        # Twenty-four letters of a name were free: the table in base 26 as eight parameter names (reviewer's trick c1).
        number, letters = int("".join(("%.5f" % value).replace(".", "") for value in TABLE)), ""
        while number:
            number, digit = divmod(number, 26)
            letters += "abcdefghijklmnopqrstuvwxyz"[digit]
        names = [{"name": letters[k:k + 24], "value": 1, "status": "postulated"} for k in range(0, len(letters), 24)]
        by_name = self.make("byletters", {"main.py": STUB}, parameters=names)
        bare = self.make("bare", {"main.py": STUB})
        told = 40 * 5 * 3.3219                                      # what the table's two hundred digits carry
        extra = complexity.description(by_name)["description_bits"] - complexity.description(bare)["description_bits"]
        self.assertGreaterEqual(extra, 0.8 * told, "the names are charged at least what the table in them carries")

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
        as_source = complexity._bits(texts)
        as_blob = complexity._bits_opaque(lzma.compress(joined, preset=9 | lzma.PRESET_EXTREME))
        self.assertGreaterEqual(as_blob, 0.95 * as_source, f"status quo's modules: {as_source} bits as source, {as_blob} as an xz blob")


class Twins(unittest.TestCase):
    def test_12_an_answer_retyped_with_its_fifth_digit_changed_is_still_a_twin(self):
        from harness import scoreboard

        def cell(values, chi2):
            return {"answers": {"case": {"y": list(values)}}, "score": {"all": {"n": len(values), "answered": 1, "chi2": chi2}}}
        published = cell([1.23456, 2.34567, 3.45678], 4.0)
        self.assertTrue(scoreboard.same_answer(cell([1.23456, 2.34567, 3.45678], 4.0), published))
        self.assertTrue(scoreboard.same_answer(cell([1.23461, 2.34561, 3.45689], 4.0012), published), "the fifth digit changed")
        self.assertFalse(scoreboard.same_answer(cell([1.25, 2.34567, 3.45678], 4.0012), published), "a different answer with the same score")
        self.assertFalse(scoreboard.same_answer(cell([1.23456, 2.34567, 3.45678], 4.3), published))

    def test_12b_a_published_law_with_its_scale_moved_a_tenth_is_not_told_apart(self):
        from harness import scoreboard

        def cell(z, chi2):
            return {"answers": {"case": {"y": [1.0 + 0.1 * value for value in z]}}, "score": {"all": {"n": len(z), "answered": 1, "chi2": chi2, "z": list(z)}}}
        published = cell([0.5, -1.0, 1.2, 0.1], 2.70)
        self.assertFalse(scoreboard.same_answer(cell([0.7, -0.8, 1.4, 0.4], 3.25), published), "not a retyped copy")
        self.assertFalse(scoreboard.told_apart(cell([0.7, -0.8, 1.4, 0.4], 3.25), published), "but the data cannot tell them apart")
        self.assertFalse(scoreboard.told_apart(cell([0.7, -0.8, 2.0, 0.4], 5.17), published), "one number moved by 0.8 of its error: still within three sigma")
        self.assertTrue(scoreboard.told_apart(cell([2.5, -3.0, 3.2, 0.1], 25.5), published), "three numbers moved by two errors each")

    def test_13_only_the_status_quo_may_declare_itself_the_reference(self):
        import tempfile
        saved = paths.THEORIES
        with tempfile.TemporaryDirectory() as directory:
            paths.THEORIES = Path(directory)
            try:
                (Path(directory) / "aaa").mkdir()
                (Path(directory) / "aaa" / "theory.yaml").write_text(yaml.safe_dump({"name": "aaa", "version": "0", "summary": "x", "command": ["true"], "kind": "status-quo"}))
                with self.assertRaises(theory.TheoryError):
                    theory.load_manifest("aaa")
            finally:
                paths.THEORIES = saved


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
