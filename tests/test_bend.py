"""Theories written in Bend 2: the harness builds them with the Bend SDK (sdk/bend, given to the build as pe_sdk/),
runs the product from the stage, and charges the row's source (without its comments) and neither the SDK nor the
binary.  The build and run tests need the bend compiler (~/.bend/bin/bend or on PATH) and skip without it."""
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from harness import metadata, paths, staging, theory, vendored  # noqa: E402

ECHO = '''# A test row: twice its input, the constant G, the parameter k, and how many values were asked for.
import Base
import ./pe_sdk/pe.bend as PE

def double(x: F32) -> F32:
  (x * 2.0 : F32)

def route(+hello: PE.Hello, +request: PE.Request, echo: Bool) -> PE.Reply:
  match echo:
    case True{}:
      PE.answer([PE.out("y", PE.map(~double, PE.nums_or(PE.inputs(request), "x"))),
        PE.out("g", [PE.constant_or(hello, "G", 0.0), PE.parameter_or(hello, "k", 0.0),
          U32.to_f32(U32.from_nat(PE.wanted(request, "y")))])])
    case False{}:
      PE.abstain("only test.echo")   # a comment with a number in it: 3.14159

def answer(+hello: PE.Hello, +request: PE.Request) -> PE.Reply:
  route(hello, request, PE.asks(request, "test.echo"))

def main() -> IO(Unit):
  PE.serve(~answer)
'''


FIT = '''# A test row: the straight line through (x, y) by least squares, with the vendored linear algebra.
import Base
import ./pe_sdk/pe.bend as PE
import ./pe_sdk/lib/linalg/linalg.bend as LA

def design(xs: List<&2, F32>) -> List<&2, List<&2, F32>>:
  match xs:
    case Nil{}:
      []
    case Con{x, t}:
      [1.0, x] <> design(t)

def coefficients(m: Maybe<&2, LA.Vec>) -> PE.Reply:
  match m:
    case None{}:
      PE.error("rank deficient")
    case Some{LA.Vec{_, data}}:
      PE.output("coefficients", data)

def solve(m: Maybe<&2, LA.Mat>, ys: List<&2, F32>) -> PE.Reply:
  match m:
    case None{}:
      PE.error("ragged design matrix")
    case Some{a}:
      coefficients(LA.lstsq(a, LA.Vec.from_list(ys)))

def answer(+hello: PE.Hello, +request: PE.Request) -> PE.Reply:
  solve(LA.Mat.from_rows(design(PE.nums_or(PE.inputs(request), "x"))), PE.nums_or(PE.inputs(request), "y"))

def main() -> IO(Unit):
  PE.serve(~answer)
'''


def bend_available():
    return shutil.which("bend") is not None or os.access(os.path.expanduser("~/.bend/bin/bend"), os.X_OK)


class Vendored(unittest.TestCase):
    def test_the_vendored_libraries_carry_no_measured_constant(self):
        found = vendored.scan()
        self.assertGreater(found["files"], 0)
        self.assertEqual(found["flags"], [], "a vendored library carries a physical constant: remove it, or list a reviewed "
                                             "coincidence in sdk/bend/lib/ALLOW")
        for package in sorted(path for path in vendored.LIB.iterdir() if path.is_dir() and path.name != "hub"):
            self.assertTrue((package / "PROVENANCE").is_file(), f"{package.name} has no PROVENANCE")
            self.assertIn(f"| `{package.name}` |", (vendored.LIB / "VENDORED.md").read_text(), f"{package.name} is not in VENDORED.md")

    def test_the_scan_finds_a_constant_in_any_unit_and_a_physics_name(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "pkg").mkdir()
            (root / "pkg" / "phys.bend").write_text(
                "import Base\n# 9.1093837e-31 in a comment is not code\n"
                "def g() -> F32:\n  6.6743e-11\n\ndef me() -> F32:\n  0.51099895\n\ndef speed_of_light() -> U32:\n  2\n"
                "def pi() -> F32:\n  3.14159265\n")
            found = vendored.scan(root)
            kinds = sorted((kind, token) for _, kind, token, _ in found["flags"])
            self.assertEqual(kinds, [("constant", "0.51099895"), ("constant", "6.6743e-11"), ("name", "speed_of_light")])
            (root / "ALLOW").write_text("pkg/phys.bend:0.51099895  # reviewed\n")
            self.assertEqual(len(vendored.scan(root)["flags"]), 2)


class Charge(unittest.TestCase):
    def test_comments_are_not_charged_and_nat_literals_are(self):
        source = b'# 6.6743e-11 in a comment\ndef f() -> Nat:\n  299792458n  # "quoted # hash"\n\ndef g() -> String:\n  "a#b"\n'
        text = staging._canonical(Path("main.bend"), source)
        self.assertNotIn("6.6743", text)
        self.assertIn('"a#b"', text)                                   # a '#' inside a string is not a comment
        self.assertEqual(text.count("\n"), source.count(b"\n"))        # lines are kept, so compiler messages still point right
        language, literals, _ = metadata.file_literals(Path("main.bend"), source)
        self.assertEqual(language, "Bend")
        self.assertIn("299792458", literals)
        self.assertNotIn("6.6743e-11", literals)


def build_and_run(test, source, questions):
    """Build a temporary Bend row from 'source' with the harness, run it sandboxed and return the replies to
    questions [(observable, inputs, outputs)]."""
    directory = Path(tempfile.mkdtemp(dir=paths.THEORIES, prefix="_tmp_bend_"))
    name = directory.name
    try:
        (directory / "main.bend").write_text(source)
        os.symlink(os.path.relpath(paths.SDK / "bend", directory), directory / "pe_sdk")    # for work by hand
        manifest = {"name": name, "version": "0", "command": [".build/theory"], "constants": [], "borrows": [],
                    "parameters": [{"name": "k", "value": 1.5, "status": "postulated"}], "observables": {},
                    "build": {"command": ["bend", "main.bend", "-o", ".build/theory"], "creates": ".build/theory"},
                    "directory": str(directory)}
        # The link to the SDK is not one of the row's files: not read, not charged, not copied to the build.
        test.assertEqual([path.name for path in theory.runtime_entries(manifest)], ["main.bend"])
        measured = metadata.analyse(manifest)
        test.assertEqual(measured["files"], 1)
        test.assertEqual(measured["opaque_files"], 0)
        theory.ensure_built(manifest)
        product = theory.build_product(manifest)
        test.assertTrue(product.is_file())
        built = product.parents[1]
        test.assertTrue((built / theory.BEND_SDK_DIRECTORY / "pe.bend").is_file())
        test.assertFalse((built / theory.BEND_SDK_DIRECTORY / "lib" / "hub").exists())   # the hub cache goes to $HOME
        test.assertNotIn("# ", (built / "main.bend").read_text())          # built from the charged (comment-free) form
        test.assertEqual(metadata.analyse(manifest)["files"], 1)             # the binary is not one of the row's files
        with theory.TheoryProcess(manifest, sandbox=True) as process:
            if theory.sandbox_backend() is not None:
                test.assertTrue(process.sandboxed)
            return [process.ask(observable, inputs, outputs) for observable, inputs, outputs in questions]
    finally:
        shutil.rmtree(directory, ignore_errors=True)
        shutil.rmtree(paths.CACHE / "build" / name, ignore_errors=True)
        shutil.rmtree(paths.CACHE / "stage" / name, ignore_errors=True)


@unittest.skipUnless(bend_available(), "the bend compiler is not installed")
class BuildAndRun(unittest.TestCase):
    def test_a_bend_row_builds_with_the_sdk_runs_sandboxed_and_is_charged_for_its_source_only(self):
        echo, other = build_and_run(self, ECHO, [("test.echo", {"x": [1.0, 2.5, -4.0]}, {"y": {"unit": "m", "n": 3}}),
                                                 ("test.other", {}, {})])
        self.assertEqual(echo["outputs"]["y"], [2.0, 5.0, -8.0])
        self.assertEqual(echo["outputs"]["g"], [0.0, 1.5, 3.0])                # no constants declared: G falls back to 0
        self.assertIn("abstain", other)

    def test_a_bend_row_imports_a_vendored_library_offline(self):
        # linalg imports BendHub packages; the sandboxed build has no network and finds them in sdk/bend/lib/hub.
        (fit,) = build_and_run(self, FIT, [("test.fit", {"x": [0.0, 1.0, 2.0, 3.0], "y": [1.0, 3.0, 5.0, 7.0]}, {})])
        intercept, slope = fit["outputs"]["coefficients"]
        self.assertAlmostEqual(intercept, 1.0, places=4)
        self.assertAlmostEqual(slope, 2.0, places=4)


if __name__ == "__main__":
    unittest.main()
