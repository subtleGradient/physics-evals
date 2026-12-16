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


if __name__ == "__main__":
    unittest.main()
