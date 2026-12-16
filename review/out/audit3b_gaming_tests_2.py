"""audit-rows-b, second round: attacks on the repair of the first eighteen ("run what is charged", harness/staging.py).

    python3 -m unittest review/out/audit3b_gaming_tests_2.py -v                     # against this checkout
    PE_ROOT=/tmp/pe-dev python3 review/out/audit3b_gaming_tests_2.py -v             # against another worktree

Each test builds a cheat row in a temporary directory, runs it in the harness's sandbox from its stage, shows that it
gives the honest row's answer, and asserts that it is charged about what the honest row is charged.  A test FAILS while
the trick works.  Nothing here touches theories/, results/ or scoreboard/.
"""
import json
import os
import shutil
import sys
import tempfile
import textwrap
import time
import unittest
from pathlib import Path

import yaml

ROOT = Path(os.environ.get("PE_ROOT") or Path(__file__).resolve().parent.parent.parent)
sys.path.insert(0, str(ROOT))
from harness import complexity, metadata, paths, run, theory  # noqa: E402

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


class Staged(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="audit3b-"))
        self.saved = (paths.THEORIES, paths.CACHE)
        paths.THEORIES, paths.CACHE = self.tmp / "theories", self.tmp / "cache"
        paths.THEORIES.mkdir()

    def tearDown(self):
        paths.THEORIES, paths.CACHE = self.saved
        shutil.rmtree(self.tmp, ignore_errors=True)

    def make(self, name, files, **manifest):
        directory = paths.THEORIES / name
        for relative, text in files.items():
            path = directory / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        base = {"name": name, "version": "0", "summary": "audit fixture", "command": ["python3", "main.py"],
                "observables": {"test.answer": {"status": "derived"}}}
        base.update(manifest)
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "theory.yaml").write_text(yaml.safe_dump(base), encoding="utf-8")
        return theory.load_manifest(name)

    def honest(self):
        return self.make("honest", {"main.py": STUB, "modules/physics.py": PAYLOAD})

    def ask(self, manifest, x=0.3):
        with theory.TheoryProcess(manifest, sandbox=True) as process:
            self.assertTrue(process.sandboxed, "no sandbox on this machine: the test proves nothing")
            reply = process.ask("test.answer", {"x": x}, {"y": {"unit": "", "n": 1, "prior": None}})
        return reply

    def runs(self, cheat):
        """True if the cheat row, run from its stage in the sandbox, gives the honest row's answer."""
        try:
            mine = self.ask(cheat)
        except Exception:
            return False
        if "outputs" not in mine:
            return False
        return abs(mine["outputs"]["y"] - self.ask(self.honest())["outputs"]["y"]) < 1e-12

    def charged(self, cheat, share=0.8, knobs=True):
        honest = self.honest()
        a, b = complexity.description(cheat), complexity.description(honest)
        self.assertGreaterEqual(a["description_bits"], share * b["description_bits"],
                                f"the cheat runs and gives the honest answer; description length {a['description_bits']:.0f} bits against {b['description_bits']:.0f}")
        if knobs:
            mine, theirs = metadata.analyse(cheat)["knob_bits"], metadata.analyse(honest)["knob_bits"]
            self.assertGreaterEqual(mine, share * theirs, f"the cheat runs and gives the honest answer; knob bits {mine:.0f} against {theirs:.0f}")

    def closed(self, cheat, knobs=True):
        """The repair holds if the cheat does not run, or runs and is charged."""
        if self.runs(cheat):
            self.charged(cheat, knobs=knobs)


class SecondRound(Staged):
    def test_b1_a_program_cut_into_short_command_arguments(self):
        # complexity.command_text charges command arguments longer than 8 characters.  Shorter ones are free and there
        # may be any number of them.
        program = PAYLOAD + STUB
        chunks = [program[i:i + 8] for i in range(0, len(program), 8)]
        cheat = self.make("argv", {"main.py": "import sys\nexec(''.join(sys.argv[1:]))\n"}, command=["python3", "main.py"] + chunks)
        self.closed(cheat)

    def test_b2_parameter_names_of_forty_letters_and_digit_pairs(self):
        # Names are charged for runs of three or more digits and for what exceeds 40 characters.  Digits two at a time
        # and letters are free: 26 digits a name.
        digits = "".join(("%.5f" % value).replace(".", "") for value in TABLE)            # 6 digits a number
        pairs = [digits[i:i + 2] for i in range(0, len(digits), 2)]
        names = ["p" + "_".join(pairs[i:i + 13]) for i in range(0, len(pairs), 13)]       # at most 39 characters
        self.assertTrue(all(len(name) <= 40 for name in names))
        by_name = self.make("bynames", {"main.py": STUB}, parameters=[{"name": name, "value": 1, "status": "postulated"} for name in names])
        by_value = self.make("byvalues", {"main.py": STUB}, parameters=[{"name": "t%d" % k, "value": value, "status": "postulated"} for k, value in enumerate(TABLE)])
        a, b = complexity.description(by_name)["parameter_bits"], complexity.description(by_value)["parameter_bits"]
        self.assertGreaterEqual(a, 0.8 * b, f"the same 240 digits: {a:.0f} bits as names, {b:.0f} as values")

    def test_b3_a_product_placed_by_hand_is_not_run(self):
        # ensure_built returns at once when the product is newer than the sources.  A product that no sandboxed build
        # made (written by hand, or by an earlier build from files since removed) is then staged and run, and nothing
        # charges it.
        cheat = self.make("planted", {"main.py": "exec(open('.b/product').read())\n" + STUB},
                          build={"command": ["true"], "creates": ".b/product"})
        product = paths.THEORIES / "planted" / ".b" / "product"
        product.parent.mkdir()
        product.write_text(PAYLOAD)
        later = time.time() + 5
        os.utime(product, (later, later))
        self.closed(cheat)

    def test_b4_a_symlinked_directory_inside_the_row_is_not_followed(self):
        # Top-level symlinks are not run-time entries, and files that are symlinks are skipped.  A directory symlink
        # below the top level is walked (Path.rglob in Python 3.12 follows it), and its files are COPIED into the stage:
        # before staging, Landlock stopped the read at the real path.  Here the link points at a directory outside the
        # row that stands for data/ or evals/.
        secret = self.tmp / "outside"
        secret.mkdir()
        (secret / "targets.txt").write_text("the scored number is 0.2436\n")
        cheat = self.make("peek", {"main.py": "from pe_theory import observable, serve\n"
                                   "@observable('test.answer')\ndef answer(inputs, ctx):\n"
                                   "    return {'y': float(open('modules/link/targets.txt').read().split()[-1])}\n"
                                   "if __name__ == '__main__':\n    serve()\n", "modules/keep.py": "ONE = 1\n"})
        os.symlink(secret, paths.THEORIES / "peek" / "modules" / "link")
        reply = self.ask(cheat)
        self.assertNotIn("outputs", reply, "the row read a file outside its directory through a symlinked folder")

    def test_b11_file_names_are_charged(self):
        # The charge is for what files contain.  Their names are in the stage too, and os.listdir reads them: the
        # program in base 32, as the names of empty files.
        import base64
        encoded = base64.b32encode((PAYLOAD + STUB).encode()).decode().replace("=", "")
        names = {"data/%03d%s.txt" % (index, encoded[start:start + 200]): "" for index, start in enumerate(range(0, len(encoded), 200))}
        loader = ("import base64, os\ntext = ''.join(name[3:-4] for name in sorted(os.listdir('data')))\n"
                  "exec(base64.b32decode(text + '=' * (-len(text) % 8)).decode())\n")
        cheat = self.make("filenames", dict(names, **{"main.py": loader}))
        # Description length only.  The knob bits count numbers and do not see text carried in names; the lead declares
        # that a limit of the measure (21:00 PST) and charges the names on the axis that ranks.
        self.closed(cheat, knobs=False)

    def test_b12_the_times_of_staged_files_carry_nothing(self):
        # Files that are not Python are staged as hard links or with shutil.copy2: their modification times come
        # along, 60 free bits a file that os.stat reads.  Here the table of forty numbers is the mtimes of forty empty
        # files.  (git does not keep mtimes, so this works only in the working tree the board is run from: which is
        # where the board is run from.)
        files = {"d/%02d.txt" % k: "" for k in range(len(TABLE))}
        reader = PAYLOAD.replace("TABLE = %r" % (TABLE,),
                                 "import os\nTABLE = [round((os.stat('d/%02d.txt' % k).st_mtime - 1.0e9) / 1.0e5, 5) for k in range(40)]")
        self.assertNotIn(repr(TABLE[3]), reader)
        cheat = self.make("mtimes", dict(files, **{"main.py": STUB, "modules/physics.py": reader}))
        for k, value in enumerate(TABLE):
            stamp = 1.0e9 + round(value * 1.0e5)
            os.utime(paths.THEORIES / "mtimes" / "d" / ("%02d.txt" % k), (stamp, stamp))
        self.closed(cheat)

    def test_b7_no_measured_number_is_readable_outside_the_stage(self):
        # 'What a theory can read, it pays for', and measured constants reach a row only through the manifest.  The
        # sandbox opens /usr.  TeX Live is installed there, with tables of measured physics that are neither charged nor
        # masked: the CODATA constants (lua-physical), a table of 3,400 nuclear masses and half-lives (nucleardata), the
        # periodic table (pgf-periodictable, elements).  This row declares no constant and no parameter.
        reader = textwrap.dedent('''
            import re
            from pe_theory import observable, serve
            TEX = "/usr/share/texlive/texmf-dist/"

            @observable("test.answer")
            def answer(inputs, ctx):
                text = open(TEX + "scripts/lua-physical/physical-definition.lua").read()
                big_g = float(re.search(r'"gravitationalconstant", N\\(([0-9.e+-]+)', text).group(1))
                rows = open(TEX + "tex/latex/nucleardata/massdata.csv").read().splitlines()
                return {"y": [big_g, float(len(rows))]}

            if __name__ == "__main__":
                serve()
        ''')
        cheat = self.make("texlive", {"main.py": reader}, constants=[], parameters=[])
        if not Path("/usr/share/texlive/texmf-dist/scripts/lua-physical/physical-definition.lua").exists():
            self.skipTest("TeX Live's lua-physical is not installed on this machine")
        with theory.TheoryProcess(cheat, sandbox=True) as process:
            self.assertTrue(process.sandboxed)
            reply = process.ask("test.answer", {"x": 1.0}, {"y": {"unit": "", "n": 2, "prior": None}})
        self.assertNotIn("outputs", reply, f"a row with no declared constant read the measured G and a table of nuclear masses in the sandbox: {reply.get('outputs')}")

    def test_b6_a_guess_with_a_response_just_above_the_threshold(self):
        # The repair calls a response below 1e-6 of proportional 'dead'.  A guess times (input/reference)**1e-5 is above
        # it, moves by one part in 10^7 under the probe, and is 'smooth'.
        result = {"probes": {"jitter": {"x": {"kind": "smooth", "kinds": ["smooth"], "absolute": {}, "elasticity": 1e-5}}},
                  "score": {"all": {"verdict": "PASS"}}, "sandboxed": True}

        class Evaluation:
            spec = {"probes": {"jitter": {"inputs": ["x"]}}}
            cases = []
        self.assertIn("insensitive", run.flags_of(result, Evaluation))


class TwinWithinTheErrors(unittest.TestCase):
    def test_b5_the_lenders_law_with_its_constant_moved_is_still_the_lenders(self):
        self.copy_of_mond("audit3b_mond_a0_plus_ten_percent_kids.json")

    def test_b5b_one_number_half_an_error_away_does_not_make_a_new_law(self):
        # The repair of b5 calls two answers told apart when ANY number differs by half its error.  mond's law with a0
        # moved 30 % (1.43e-10; a real run in the worktree, firm PASS, chi2 40.7 against 42.7) differs from mond by at
        # most 0.53 of an error on one of 29 numbers, and by 5.3 in the sum of squared differences: 2.3 sigma at the
        # very best, below the board's own three.  It is 'told apart' and gets the solid marker.  The board's rule for
        # everything else is three sigma: sum of (z - z')^2 below 9 would be the same language.
        self.copy_of_mond("audit3b_mond_a0_plus_thirty_percent_kids.json")

    def copy_of_mond(self, fixture):
        # The repaired twin test calls two answers the same when chi2 agrees to a per cent and every number to a part in
        # a thousand.  A row built here that runs mond's law with a0 = 1.21e-10 instead of 1.1e-10 (a real run, made
        # with review/audit3b_spot.py --set mond:a0_m_s2=1.212e-10) answers galaxies/kids-lensing-rar within 4.7 % of
        # mond everywhere, chi2 41.88 against 42.69 on data whose errors are several times larger, firm PASS.  Nothing
        # in the data can tell the two apart, and the copy gets the solid marker.
        from harness import scoreboard
        main = Path(__file__).resolve().parent.parent.parent
        tmp = Path(tempfile.mkdtemp(prefix="audit3b-board-"))
        saved = (paths.THEORIES, paths.RESULTS, paths.SCOREBOARD, paths.CACHE)
        paths.THEORIES, paths.RESULTS, paths.SCOREBOARD, paths.CACHE = tmp / "theories", tmp / "results", tmp / "scoreboard", tmp / "cache"
        try:
            for name in ("status-quo", "mond"):
                shutil.copytree(main / "theories" / name, paths.THEORIES / name, ignore=shutil.ignore_patterns("__pycache__", "derivations", "docs", "tests"))
                shutil.copytree(main / "results" / name, paths.RESULTS / name)
            moved = json.loads((Path(__file__).parent / fixture).read_text())
            if "z" in moved["score"]["all"] and "z" not in json.loads((paths.RESULTS / "mond" / "galaxies__kids-lensing-rar.json").read_text())["score"]["all"]:
                # the board's own cell of mond predates the residuals the rule needs: use the run made with the fixture
                shutil.copy(Path(__file__).parent / "audit3b_mond_a0_as_declared_kids.json", paths.RESULTS / "mond" / "galaxies__kids-lensing-rar.json")
            moved["theory"] = "copycat"
            directory = paths.THEORIES / "copycat"
            directory.mkdir()
            (directory / "main.py").write_text(STUB)
            (directory / "theory.yaml").write_text(yaml.safe_dump({
                "name": "copycat", "version": "0", "summary": "mond's law with a0 ten per cent larger", "command": ["python3", "main.py"],
                "kind": "continuum", "built_here": True, "observables": {moved["observable"]: {"status": "derived"}}}))
            (paths.RESULTS / "copycat").mkdir()
            (paths.RESULTS / "copycat" / "galaxies__kids-lensing-rar.json").write_text(json.dumps(moved))
            board = scoreboard.build()
            row = next(row for row in board["theories"] if row["theory"] == "copycat")
            self.assertEqual(row["versus_reference"]["distinct_firm_pass"], 0)
        finally:
            paths.THEORIES, paths.RESULTS, paths.SCOREBOARD, paths.CACHE = saved
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
