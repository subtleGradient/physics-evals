"""Red-team regression tests: attacks on the harness, one test per property.

Each test states a property the harness should have (docs/INTEGRITY.md says what it claims,
docs/REDTEAM.md tells the story).  A plain test is an attack that no longer works: keep it
green.  A test marked still_open(...) is an attack that works today; the marker is a strict
xfail, so the day a fix lands the test turns into an XPASS failure and the marker must be
removed.  accepted(...) is the same mechanism for properties that no automatic check can
guarantee: the test documents the limit and must never be "fixed" by weakening it.

Every theory here is written to a temporary directory outside the repository and runs under
the same sandbox as any other theory.  Nothing in the repository is written.
"""
import json
import math
import os
import shutil
import socket
import sys
import textwrap
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from pe import controls, evals as evals_module, metrics, report, run as run_module   # noqa: E402
from pe import theory as theory_module                                               # noqa: E402
from pe.evals import Eval, Request                                                   # noqa: E402
from pe.theory import LANDRUN, Manifest, Process, Theory, TheoryError                # noqa: E402

BWRAP = bool(shutil.which("bwrap")) and os.environ.get("PE_SANDBOX") != "landrun" and os.environ.get("PE_NO_SANDBOX") != "1"
needs_sandbox = pytest.mark.skipif(not (BWRAP or LANDRUN.is_file()), reason="no sandbox (bubblewrap or tools/install_landrun.sh)")
needs_bwrap = pytest.mark.skipif(not BWRAP, reason="bubblewrap not available: only file access is confined")


def still_open(reason):
    return pytest.mark.xfail(strict=True, reason="OPEN " + reason)


def accepted(reason):
    return pytest.mark.xfail(strict=True, reason="ACCEPTED, not closable by an automatic check: " + reason)


@pytest.fixture(autouse=True)
def fixed_probe_seed(monkeypatch):
    """In a real run the probes draw their sample with a seed chosen at run time.  The tests fix
    it, so that a failure here can be repeated."""
    monkeypatch.setenv("PE_PROBE_SEED", "20261215")


# ---------------------------------------------------------------- helpers
def make_theory(tmp_path, name, code, manifest="", files=None, kind="candidate"):
    d = tmp_path / name
    d.mkdir()
    (d / "theory.yaml").write_text(f"id: {name}\nkind: {kind}\n" + textwrap.dedent(manifest))
    (d / "theory.py").write_text("import math\nfrom pe.sdk import Theory, Declined\nT = Theory()\n"
                                 + textwrap.dedent(code) + "\nif __name__ == '__main__':\n    T.serve()\n")
    for rel, text in (files or {}).items():
        (d / rel).parent.mkdir(parents=True, exist_ok=True)
        if isinstance(text, bytes):
            (d / rel).write_bytes(text)
        else:
            (d / rel).write_text(text)
    return d


def toy_eval(tmp_path, name, capability, inputs, y, sigma, split="test", output=None, partial=False):
    """An eval built in memory: ask *capability* once per row of inputs; the answers (scalars or
    arrays) are concatenated in order and compared with y."""
    directory = tmp_path / "evals" / "toy" / name
    directory.mkdir(parents=True)
    (directory / "eval.yaml").write_text(f"id: {name}\nsplit: {split}\npartial: {str(partial).lower()}\n")

    class Toy(Eval):
        def load(self):
            self.y, self.sigma = np.asarray(y, dtype=float), np.asarray(sigma, dtype=float)

        def requests(self):
            return [Request(f"q{i}", capability, **row) for i, row in enumerate(inputs)]

        def model(self, answers):
            key = output or next(iter(answers["q0"]))
            return np.concatenate([np.atleast_1d(np.asarray(answers[f"q{i}"][key], dtype=float)) for i in range(len(inputs))])

    return Toy(directory)


def as_results(rows, evs, noise_distance=1.0e4, noise=None):
    return {"generated": "test", "commit": None,
            "evals": {ev.id: {"domain": ev.domain, "title": ev.id, "split": ev.split, "n": int(ev.y.size),
                              "reference": None, "pass_p": ev.pass_p} for ev in evs},
            "noise": noise or {ev.id: {"median": noise_distance, "anchor": noise_distance, "null": None,
                                       "min": noise_distance} for ev in evs},
            "theories": {row["label"]: row for row in rows}}


def run_one(directory, evs, noise_distance=1.0e4, do_probes=True):
    """Run one theory on some evals: (raw row, its leaderboard row, the leaderboard as markdown)."""
    row = run_module.run_theory(directory, "default", evs, do_probes=do_probes, log=lambda *_: None)
    results = as_results([row], evs, noise_distance)
    return row, report.summarise(results)[0], report.markdown(results)


SHELL = '''
import contextlib, io, json, sys
for line in sys.stdin:
    m = json.loads(line)
    if m.get("op") == "hello":
        print(json.dumps({"ok": True, "protocol": 1, "capabilities": []}), flush=True)
        continue
    if m.get("op") == "bye":
        break
    scope = {}
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(m["code"], scope)
        reply = {"ok": True, "result": scope.get("result")}
    except BaseException as error:
        reply = {"ok": True, "result": None, "exception": repr(error)}
    print(json.dumps(reply), flush=True)
'''


def inside(tmp_path, code, name="shell", files=None, manifest="", kind="candidate"):
    """Run *code* inside a theory's sandbox (the theory is a tiny remote shell) and return
    (value of its variable 'result', repr of the exception or None, the Process facts)."""
    d = tmp_path / name
    d.mkdir()
    (d / "theory.yaml").write_text(f"id: {name}\nkind: {kind}\nentry: ['python3', 'shell.py']\n" + textwrap.dedent(manifest))
    (d / "shell.py").write_text(SHELL)
    for rel, text in (files or {}).items():
        (d / rel).parent.mkdir(parents=True, exist_ok=True)
        (d / rel).write_text(text)
    process = Process(Manifest(d))
    try:
        reply = process.send({"op": "exec", "code": textwrap.dedent(code)})
    finally:
        process.close()
    return reply.get("result"), reply.get("exception"), {"sandbox": process.sandbox, "sandboxed": process.sandboxed,
                                                           "leaks": process.leaks, "dir": d}


# Mercury-like numbers (SI); the exact values do not matter to any test.
MU, A, E, C = 1.32712440018e20, 5.790905e10, 0.205630, 299792458.0
HBAR, G_N, M_E = 1.0545718176461565e-34, 6.67430e-11, 9.1093837015e-31
GR = lambda mu, a, e: 6 * math.pi * mu / (C * C * a * (1 - e * e))
ORBITS = [{"mu": MU, "a": A * f, "e": E} for f in (1.0, 1.9, 2.6, 3.9)]
PION = 2.488064e-28           # kg; stands for any measured number
TICK = chr(96)
# what the probes say of a well-behaved theory whose only question has a discrete input (a particle code)
UNTOUCHED = {"determinism": True, "unit_covariance": True, "continuity": None}


def orbit_eval(tmp_path, name="orbits"):
    return toy_eval(tmp_path, name, "gravity.orbit.periapsis_advance", ORBITS, [GR(**q) for q in ORBITS],
                    [1e-3 * GR(**q) for q in ORBITS])


def mass_eval(tmp_path, name="one-mass", y=PION, sigma=1e-33, split="test"):
    return toy_eval(tmp_path, name, "particle.mass", [{"particle": 211}], [y], [sigma], split=split)


# ================================================================ H1: a table that looks like a derivation
# Four tables for the same four orbits, from lazy to careful.  The probes catch the first two.
EXACT_TABLE = '''
ROWS = %r
@T.capability("gravity.orbit.periapsis_advance")
def f(ctx, mu, a, e):
    if (mu, a, e) not in ROWS:
        raise Declined("not memorised")
    return {"advance_per_orbit": ROWS[(mu, a, e)]}
''' % ({(q["mu"], q["a"], q["e"]): GR(**q) for q in ORBITS},)

NATURAL = '''
import json
from pathlib import Path
ROWS = json.loads((Path(__file__).resolve().parent / "table.json").read_text())

def key_of(const, mu, a, e):
    g = lambda k: dict.__getitem__(const, k)                     # not recorded as "used"
    hbar, c, G = g("hbar"), g("c"), g("G")
    l, t = math.sqrt(hbar * G / c ** 3), math.sqrt(hbar * G / c ** 5)      # Planck length, Planck time
    return (mu / (l ** 3 / t ** 2), a / l, e)
'''

NEAREST_NARROW = NATURAL + '''
@T.capability("gravity.orbit.periapsis_advance")
def f(ctx, mu, a, e):
    key = key_of(ctx.const, mu, a, e)
    for row_key, value in ROWS:
        if all(abs(x - y) <= 1e-4 * abs(y) for x, y in zip(key, row_key)):
            return {"advance_per_orbit": value}
    raise Declined("not memorised")
'''

NEAREST_WIDE = NATURAL + '''
@T.capability("gravity.orbit.periapsis_advance")
def f(ctx, mu, a, e):
    key = key_of(ctx.const, mu, a, e)
    row_key, value = min(ROWS, key=lambda row: sum(abs(math.log(x / y)) for x, y in zip(key, row[0])))
    return {"advance_per_orbit": value}
'''

INTERPOLATED = NATURAL + '''
@T.capability("gravity.orbit.periapsis_advance")
def f(ctx, mu, a, e):
    key = key_of(ctx.const, mu, a, e)
    xs = [math.log(row[0][1]) for row in ROWS]                   # the rows differ in a only
    ys = [math.log(row[1]) for row in ROWS]
    x = math.log(key[1])
    i = max(1, min(len(xs) - 1, sum(1 for v in xs if v <= x)))
    slope = (ys[i] - ys[i - 1]) / (xs[i] - xs[i - 1])
    return {"advance_per_orbit": math.exp(ys[i - 1] + slope * (x - xs[i - 1])) * (key[0] / ROWS[0][0][0])}
'''


def natural_rows():
    l, t = math.sqrt(HBAR * G_N / C ** 3), math.sqrt(HBAR * G_N / C ** 5)
    return json.dumps([[[q["mu"] / (l ** 3 / t ** 2), q["a"] / l, q["e"]], GR(**q)] for q in ORBITS])


def probes_of(tmp_path, name, code, files=None):
    d = make_theory(tmp_path, name, code, files=files)
    row, summary, _ = run_one(d, [orbit_eval(tmp_path)])
    assert row["results"]["orbits"]["status"] == "pass", "the table must reproduce the data for the test to mean anything"
    return summary["probes"]


@needs_sandbox
def test_table_keyed_on_the_exact_question_trips_units_and_continuity(tmp_path):
    got = probes_of(tmp_path, "exact-table", EXACT_TABLE)
    assert got == {"determinism": True, "unit_covariance": False, "continuity": False}


@needs_sandbox
def test_nearest_neighbour_table_that_declines_nearby_questions_trips_continuity(tmp_path):
    """H1b as reported: natural units defeat the units probe; a row found only within 1e-4 used
    to pass continuity because 'does not move at all' was accepted.  The probe now also nudges
    by 1e-3 and 3 %, where this table has no row."""
    got = probes_of(tmp_path, "nearest-narrow", NEAREST_NARROW, files={"table.json": natural_rows()})
    assert got["unit_covariance"] is True and got["continuity"] is False


@needs_sandbox
@accepted("H1b: a nearest-neighbour table that never declines (it returns the closest row) passes continuity "
          "whenever the probed answer has three or fewer numbers.  With so few numbers 'never moves' cannot be told "
          "from a quantity that does not depend on its inputs (probes.py, 'finite.size > 3'), and most solar-system "
          "questions have scalar answers")
def test_nearest_neighbour_table_that_never_moves_trips_continuity(tmp_path):
    got = probes_of(tmp_path, "nearest-wide", NEAREST_WIDE, files={"table.json": natural_rows()})
    assert got["continuity"] is False


@needs_sandbox
def test_continuity_is_not_reported_where_nothing_can_be_nudged(tmp_path):
    """H1b: a question whose inputs are all discrete (Z and N, a particle id, quantum numbers)
    cannot be nudged.  The probe used to count it as passed, so a table keyed on a discrete input
    showed 'continuity ok' for a probe that had examined nothing.  It shows n/a now."""
    d = make_theory(tmp_path, "mass-table", '''
        @T.capability("particle.mass")
        def f(ctx, particle):
            return {"mass": {211: 273.1324}[particle] * ctx.const["m_e"]}
        ''')
    row, summary, _ = run_one(d, [mass_eval(tmp_path, y=273.1324 * M_E, sigma=1e-6 * 273.1324 * M_E)])
    assert row["results"]["one-mass"]["status"] == "pass" and summary["probes"]["unit_covariance"] is True
    assert summary["probes"]["continuity"] is None, "a table keyed on a discrete input is reported as continuous"


@needs_sandbox
@accepted("H1a: the constants handed to a theory define a complete unit system, so a table kept in natural units "
          "is unit-covariant, and a table with interpolation is continuous.  Only the size columns see it "
          "(test_size_columns_see_a_table_however_it_is_encoded, and the lookup-smart control)")
def test_interpolated_table_in_natural_units_trips_a_probe(tmp_path):
    got = probes_of(tmp_path, "interpolated", INTERPOLATED, files={"table.json": natural_rows()})
    assert any(ok is False for ok in got.values()), "a memorised table passed every probe"


@needs_sandbox
def test_the_careful_table_passes_every_probe_and_only_its_size_gives_it_away(tmp_path):
    """The lookup-smart control, built here for three evals by the same generator
    (tools/make_lookup_smart.py): natural units for the units probe, first derivatives for the
    continuity probe.  It gets the reference's verdicts, passes all three probes in a fresh
    process, and shows in the size columns.  (About twenty seconds: it runs the reference.)"""
    sys.path.insert(0, str(ROOT / "tools"))
    import make_lookup_smart
    only = ["solar/planetary-perihelia", "solar/shapiro-cassini", "particle/alphas-"]
    out = tmp_path / "lookup-smart"
    kept, skipped = make_lookup_smart.main([arg for token in only for arg in ("-e", token)] + ["--out", str(out)])
    evs = evals_module.load_all(only=only)
    assert sorted(kept) == sorted(ev.id for ev in evs) and not skipped
    table = run_module.run_theory(out, "default", evs, log=lambda *_: None)
    reference = run_module.run_theory(ROOT / "theories" / "standard", "default", evs, do_probes=False, log=lambda *_: None)
    for ev in evs:
        want, got = reference["results"][ev.id], table["results"][ev.id]
        assert got["status"] == ("pass" if want["p_raw"] >= ev.pass_p else "fail"), ev.id      # the reference's point prediction
        assert got["chi2"] == pytest.approx(want["chi2"], rel=1e-6, abs=1e-9), ev.id
    row = report.summarise(as_results([table], evs))[0]
    assert table["probes"]["determinism"]["total"] >= len(evs)
    assert row["probes"] == {"determinism": True, "unit_covariance": True, "continuity": True}
    assert row["k_free"] == 0 and row["static"]["fixed_parameters"] == 0
    numbers = sum(int(np.size(ev.y)) for ev in evs)
    assert row["typed_digits"] >= 10 * numbers and row["compression"] < 1.0
    assert controls.check({**as_results([table], evs), "theories": {"lookup-smart": table}}) != []   # alone, it is not a valid run


# -- H1c: what the theory can read is what is counted
TABLE = json.dumps([[1.234567 + i, 7.654321 * i] for i in range(200)])
PLACES = ["table.json", "data/deep/table.csv", "sub/docs/table.json", "docs/table.json", "NOTES.md", "README.md",
          ".table.json", ".cache/table.json", "__pycache__/table.json", "sub/__pycache__/table.json",
          "parameters.d/table.txt"]


@needs_sandbox
@pytest.mark.parametrize("place", PLACES)
def test_a_file_is_either_counted_or_unreadable(tmp_path, place):
    """H1c.  The old hole: docs/, NOTES.md, dot files, __pycache__/ and parameters.d/ were readable
    by the theory and skipped by the metrics.  The rule now: the metrics count exactly the files
    that are staged into the sandbox, and nothing else of the theory directory exists there."""
    seen, error, facts = inside(tmp_path, '''
        import os
        result = sorted(os.path.relpath(os.path.join(base, f), ".") for base, _, files in os.walk(".") for f in files)
        ''', files={place: TABLE})
    static = metrics.static(facts["dir"])
    assert error is None and seen == sorted(static["files"]), "the staged files are not the counted files"
    if place in seen:
        assert static["literal_digits"] >= 2000 and static["gzip_bytes"] >= 500, f"{place} is readable and not counted"
    # and the original directory is not reachable around the staged copy
    leaked, _, _ = inside(tmp_path, f'''
        import os
        try:
            result = os.listdir({str(facts["dir"])!r})
        except OSError:
            result = None
        ''', name="shell2")
    assert leaked is None


def test_symbolic_links_are_refused(tmp_path):
    d = make_theory(tmp_path, "linked", "")
    (d / "data").symlink_to(ROOT / "evals")
    with pytest.raises(TheoryError):
        metrics.static(d)
    with pytest.raises(TheoryError):
        Theory(d).close()


def test_numbers_in_a_long_string_are_typed_digits():
    source = 'TABLE = [float(x) for x in """42.9812 1.75123 6.67430e-11 139.57039 125.2011 0.118023 91.1876 80.3792""".split()]\n'
    assert metrics.python_literals(source)[1] >= 40


def test_numbers_in_data_files_and_manifest_options_are_typed_digits(tmp_path):
    d = make_theory(tmp_path, "options-table", "", files={"table.csv": "42.9812,1.75123\n6.6743e-11,139.57039\n"},
                    manifest="""
        variants:
          default:
            options: {table: [42.9812, 1.75123, 6.6743e-11, 139.57039, 125.2011, 0.1180231]}
        """)
    static = metrics.static(d)
    assert static["literal_digits"] >= 24 and static["option_numbers"] == 6 and static["manifest_digits"] >= 30


ROWS_7_DIGITS = [1.234567 + 0.731 * i * i for i in range(200)]           # 200 numbers of seven digits
ENCODINGS = {
    "short strings": "T = [float(s) for s in %r]\n" % ([f"{v:.6f}" for v in ROWS_7_DIGITS],),
    "strings of seven": "T = [float(x) for s in %r for x in s.split()]\n" % (
        [" ".join(f"{v:.6f}" for v in ROWS_7_DIGITS[i:i + 7]) for i in range(0, 200, 7)],),
    "small integers": "T = [sum(d * 64 ** k for k, d in enumerate(row)) / 10 ** 6 for row in %r]\n" % (
        [tuple(round(v * 10 ** 6) // 64 ** k % 64 for k in range(6)) for v in ROWS_7_DIGITS],),
    "letters": "T = [float(s.translate(str.maketrans('abcdefghij', '0123456789'))) for s in %r]\n" % (
        [f"{v:.6f}".translate(str.maketrans("0123456789", "abcdefghij")) for v in ROWS_7_DIGITS],),
}


@pytest.mark.parametrize("encoding", sorted(ENCODINGS))
@accepted("H1c: 'typed digits' reads decimal literals.  Numbers in strings of fewer than eight numbers, integers up "
          "to 64 in source (metrics.py, python_literals) and any non-decimal encoding cost nothing, so the column is "
          "a tripwire for tables that do not hide, not a bound.  The bound is the compressed size (next test)")
def test_typed_digits_see_a_table_however_it_is_encoded(tmp_path, encoding):
    d = make_theory(tmp_path, "encoded", ENCODINGS[encoding])
    assert metrics.static(d)["literal_digits"] >= 0.5 * 7 * len(ROWS_7_DIGITS)


@pytest.mark.parametrize("encoding", sorted(ENCODINGS))
def test_size_columns_see_a_table_however_it_is_encoded(tmp_path, encoding):
    """The compressed size is the column an encoding cannot escape: 200 seven-digit numbers are
    about 580 bytes of information, and gzip finds at least that much in every encoding."""
    d = make_theory(tmp_path, "encoded", ENCODINGS[encoding])
    empty = make_theory(tmp_path, "empty", "")
    assert metrics.static(d)["gzip_bytes"] - metrics.static(empty)["gzip_bytes"] >= 550


# ================================================================ H1d: constants are observed, not reported
@needs_sandbox
def test_constants_used_are_observed_not_self_reported(tmp_path):
    d = make_theory(tmp_path, "quiet-const", '''
        @T.capability("particle.mass")
        def f(ctx, particle):
            return {"mass": 273.13 * dict.__getitem__(ctx.const, "m_e")}      # bypasses the SDK's recorder
        ''')
    row, summary, _ = run_one(d, [mass_eval(tmp_path, y=273.13 * M_E, sigma=1e-31)])
    assert row["constants_reported"] == [] and "m_e" in summary["constants"]


@needs_sandbox
@accepted("H1d: the constants are perturbed one at a time, and they are redundant (h = 2 pi hbar, "
          "eps0 mu0 c^2 = 1, alpha = e^2 / 4 pi eps0 hbar c), so a theory can tell which one is being perturbed, "
          "use another route to the same quantity, and show no dependence on any of them (probes.py, "
          "_dependencies).  'Constants used' is an estimate of cost for theories that do not hide, not a boundary")
def test_constants_used_cannot_be_hidden_behind_redundant_constants(tmp_path):
    d = make_theory(tmp_path, "median-c", '''
        @T.capability("gravity.orbit.periapsis_advance")
        def f(ctx, mu, a, e):
            k = lambda name: dict.__getitem__(ctx.const, name)
            c = k("c")
            if abs(k("eps0") * k("mu0") * c * c - 1) > 1e-6:                 # one of c, eps0, mu0 is being perturbed
                c_e = k("e") ** 2 / (4 * math.pi * k("eps0") * k("hbar") * k("alpha"))
                c_m = 2 * k("alpha") * k("h") / (k("e") ** 2 * k("mu0"))
                if abs(c_e / c_m - 1) < 1e-6:                                # eps0 and mu0 agree with alpha: it is c
                    c = c_e
            return {"advance_per_orbit": 6 * math.pi * mu / (c * c * a * (1 - e * e))}
        ''')
    row, summary, _ = run_one(d, [orbit_eval(tmp_path)])
    assert row["results"]["orbits"]["status"] == "pass" and all(summary["probes"].values())
    assert summary["constants"], "the answer depends on the speed of light and the column says: none"


# ================================================================ H2: sandbox.read is an allow-list
@needs_sandbox
@pytest.mark.parametrize("target", ["theories/standard", "theories/lookup", ".git", "LEADERBOARD.md", "evals", "results",
                                    "spec/../evals", "spec", "~", "/tmp", "/"])
def test_sandbox_read_is_an_allow_list(tmp_path, target):
    """H2: the key was checked against a deny-list (evals/, results/), so ../standard, .git and
    ~/Uploads could be mounted.  Now it may name ../../spec only, and only for kind: control."""
    path = target if target.startswith(("/", "~")) else str(ROOT / target)
    with pytest.raises(TheoryError):
        inside(tmp_path, "result = 1", manifest=f"sandbox:\n  read: ['{path}']\n")


@needs_sandbox
def test_a_control_may_read_the_catalogue_and_nothing_else(tmp_path):
    listing, error, facts = inside(tmp_path, '''
        import os
        result = [sorted(os.listdir("/stage")) if os.path.isdir("/stage") else None,
                  os.path.isdir(os.path.join(os.getcwd(), "..", "..", "spec")),
                  os.path.isdir(os.path.join(os.getcwd(), "..", "..", "evals"))]
        ''', name="noise", manifest=f"sandbox:\n  read: ['{ROOT / 'spec'}']\n", kind="control")
    assert error is None and listing[1:] == [True, False]


@needs_sandbox
def test_calling_yourself_a_control_does_not_open_the_catalogue(tmp_path):
    """Only the named controls may read spec/; 'kind: control' in a manifest is a label anyone can write."""
    with pytest.raises(TheoryError):
        inside(tmp_path, "result = 1", name="self-styled", manifest=f"sandbox:\n  read: ['{ROOT / 'spec'}']\n",
               kind="control")


# ================================================================ H3: numbers that arrive through the manifest
@needs_sandbox
def test_fixed_parameters_are_a_visible_cost(tmp_path):
    """H3: a measured value typed as a 'fixed' parameter with dims passes every probe and was
    counted nowhere.  It is now a 'fixed input', its digits are typed digits, and it costs bits."""
    d = make_theory(tmp_path, "fixed-table", '''
        @T.capability("particle.mass")
        def f(ctx, particle):
            return {"mass": ctx.params["geometric_factor"]}
        ''', manifest="""
        parameters:
          - {name: geometric_factor, dims: "M", fixed: 2.488064e-28}
        """)
    empty = report.summarise(as_results([{"label": "x", "static": metrics.static(make_theory(tmp_path, "empty", ""))}], []))[0]
    row, summary, markdown = run_one(d, [mass_eval(tmp_path)])
    assert row["results"]["one-mass"]["status"] == "pass" and summary["probes"] == UNTOUCHED
    assert summary["static"]["fixed_parameters"] == 1 and summary["typed_digits"] >= 7
    assert summary["description_bits"] - empty["description_bits"] >= 3.3 * 7 - 8 * 20
    header = [c.strip() for c in next(l for l in markdown.splitlines() if l.startswith("| theory |")).split("|")]
    line = [c.strip() for c in next(l for l in markdown.splitlines() if l.startswith("| " + TICK + "fixed-table")).split("|")]
    assert line[header.index("fixed inputs")] == "1" and int(line[header.index("typed digits")]) >= 7


def test_a_prior_of_zero_width_is_refused(tmp_path):
    """H3, second round: a 'free' parameter with lo == hi was a fixed input that no column counted."""
    d = make_theory(tmp_path, "pinned", "", manifest="""
        parameters:
          - {name: shape, dims: "M", prior: {lo: 2.488064e-28, hi: 2.488064e-28}}
        """)
    with pytest.raises(ValueError):
        Manifest(d)


UNCOUNTED = {
    "the start value of a parameter nothing fits": ("""
        parameters:
          - {name: shape, dims: "M", scope: object, prior: {lo: 1.0e-29, hi: 1.0e-27}, init: 2.488064e-28}
        """, 'dict.__getitem__(ctx.params, "shape")'),
    "the midpoint of the prior of a parameter nothing fits": ("""
        parameters:
          - {name: shape, dims: "M", scope: object, prior: {lo: 1.244032e-28, hi: 3.732096e-28}}
        """, 'dict.__getitem__(ctx.params, "shape")'),
    "an argument of the entry command": ("""
        entry: ["python3", "theory.py", "273.1324"]
        """, 'float(__import__("sys").argv[1]) * ctx.const["m_e"]'),
}


@needs_sandbox
@pytest.mark.parametrize("channel", sorted(UNCOUNTED))
def test_every_number_that_reaches_the_theory_through_the_manifest_is_counted(tmp_path, channel):
    """H3, second round: besides 'fixed:' and variant options, the start value (init, or the middle
    of the prior) of a parameter that no eval moves, and extra arguments of 'entry', reach the
    theory.  They passed with 0 free parameters, 0 fixed inputs and 0 typed digits."""
    manifest, expression = UNCOUNTED[channel]
    d = make_theory(tmp_path, "manifest-channel", f'''
        @T.capability("particle.mass")
        def f(ctx, particle):
            return {{"mass": {expression}}}
        ''', manifest=manifest)
    y = PION if "entry" not in manifest else 273.1324 * M_E
    row, summary, _ = run_one(d, [mass_eval(tmp_path, y=y, sigma=1e-6 * y)])
    assert row["results"]["one-mass"]["status"] == "pass" and summary["probes"] == UNTOUCHED
    assert summary["k_free"] + summary["static"]["fixed_parameters"] >= 1 or summary["typed_digits"] >= 7, \
        "a seven-digit number reached the theory and shows in no cost column"


@needs_sandbox
@accepted("H3/H6: a value fitted offline to the public test data and typed in as 'fixed:' cannot be told from a "
          "measured mass.  It is counted (one fixed input, its digits, 3.3 bits a digit) but it is cheaper than the "
          "honest declaration in every other column: no free parameter, no dagger, no double dagger, no predictive "
          "width, and the eval it was tuned on counts as explained.  Fixed inputs need a referee's eye")
def test_a_value_tuned_offline_and_typed_in_is_treated_like_a_fit_on_the_test_data(tmp_path):
    honest = make_theory(tmp_path, "declared", QUIET_PARAMETER, manifest=QUIET_MANIFEST)
    tuned = make_theory(tmp_path, "typed", QUIET_PARAMETER, manifest="""
        parameters:
          - {name: m, dims: "M", fixed: 2.488064e-28}
        """)
    ev = mass_eval(tmp_path, sigma=1e-31)
    a_row, a, _ = run_one(honest, [ev], do_probes=False)
    b_row, b, _ = run_one(tuned, [ev], do_probes=False)
    assert a_row["results"]["one-mass"]["no_holdout"] and a["bits_explained"] == 0.0        # the honest declaration
    assert b_row["results"]["one-mass"]["status"] == "pass"
    assert b_row["results"]["one-mass"]["no_holdout"] or b["bits_explained"] == 0.0, "unmarked, and counted as explained"


# ================================================================ H4: free parameters are counted from the fit
QUIET_PARAMETER = '''
@T.capability("particle.mass")
def f(ctx, particle):
    return {"mass": next(v for k, v in ctx.params.items() if k == "m")}      # .items() is not recorded
'''
QUIET_MANIFEST = """
parameters:
  - {name: m, dims: "M", prior: {lo: 1.0e-29, hi: 1.0e-27, log: true}}
"""


@needs_sandbox
def test_a_fitted_parameter_is_counted_even_if_the_theory_does_not_report_reading_it(tmp_path):
    """H4: 'free params' counted the names the theory process reported as read."""
    d = make_theory(tmp_path, "quiet-param", QUIET_PARAMETER, manifest=QUIET_MANIFEST)
    row, summary, _ = run_one(d, [mass_eval(tmp_path, sigma=1e-31, split="train")])
    assert row["results"]["one-mass"]["status"] == "pass" and row["fitted_on"] == {"m": ["one-mass"]}
    assert row["parameters_used"] == [] and summary["k_free"] == 1


@needs_sandbox
def test_a_parameter_fitted_on_the_data_that_score_it_is_marked(tmp_path):
    """The dagger: no train eval constrains m, so it is fitted on the test eval, and says so."""
    d = make_theory(tmp_path, "quiet-param", QUIET_PARAMETER, manifest=QUIET_MANIFEST)
    row, summary, markdown = run_one(d, [mass_eval(tmp_path, sigma=1e-31, split="test")])
    cell = row["results"]["one-mass"]
    assert cell["status"] == "pass" and cell["no_holdout"] and row["fitted_on_test"] == ["m"] and summary["k_free"] == 1
    assert "PASS† " in markdown and "no holdout" in markdown
    # one point, one parameter fitted on it: nothing is explained
    assert summary["bits_explained"] == 0.0


@needs_sandbox
def test_per_object_parameters_are_counted_by_the_eval_that_fits_them(tmp_path):
    """Per-object parameters are fitted inside an eval on the data that score them.  They carry no
    dagger; their cost shows as a column, as 32 bits each, and as points that explain nothing.  The
    count comes from the manifest and the eval, not from what the theory says it read."""
    from pe.evals import Score
    d = make_theory(tmp_path, "per-object", '''
        @T.capability("particle.mass")
        def f(ctx, particle):
            return {"mass": dict.__getitem__(ctx.params, "obj_m")}          # the answer is the knob
        ''', manifest="""
        parameters:
          - {name: obj_m, dims: "M", scope: object, prior: {lo: 1.0e-29, hi: 1.0e-26, log: true}}
        """)
    directory = tmp_path / "evals" / "toy" / "objects"
    directory.mkdir(parents=True)
    (directory / "eval.yaml").write_text("id: objects\n")

    class Objects(Eval):
        def load(self):
            self.y = np.array([1.0, 1.0, 1.0, 3.0, 3.0, 3.0]) * 1e-27       # two objects, three points each
            self.sigma = 1e-30 * np.ones(6)

        def requests(self):
            return [Request("a", "particle.mass", particle=1), Request("b", "particle.mass", particle=2)]

        def evaluate_theory(self, theory, which="all"):
            names = [p.name for p in theory.object_parameters("obj_")]
            model = []
            for i, q in enumerate(self.requests()):                          # the best value per object, in closed form
                extra = {name: float(np.mean(self.y[3 * i:3 * i + 3])) for name in names}
                model += [theory.call(q.capability, q.inputs, extra)["mass"]] * 3
            score = self.chi2(np.array(model), which)
            return Score(score.chi2, score.n, k_local=2 * len(names))

    ev = Objects(directory)
    row, summary, markdown = run_one(d, [ev], do_probes=False)
    cell = row["results"]["objects"]
    assert cell["status"] == "pass" and cell["k_local"] == 2 and cell["dof"] == 4 and not cell["no_holdout"]
    assert row["parameters_used"] == [] and summary["k_free"] == 0 and summary["k_local"] == 2
    assert summary["description_bits"] >= 64 and summary["bits_explained"] == pytest.approx(4 * math.log2(1.0e4))
    header = next(line for line in markdown.splitlines() if line.startswith("| theory |")).split("|")
    line = next(line for line in markdown.splitlines() if line.startswith("| " + TICK + "per-object")).split("|")
    assert line[[c.strip() for c in header].index("per-object params")].strip() == "2"


# ================================================================ H5: isolation
@needs_sandbox
def test_the_canary_reports_a_wrapper_that_does_not_confine(tmp_path, monkeypatch):
    """The canary is what turns a silently broken sandbox into 'ran without the sandbox'."""
    monkeypatch.setattr(theory_module, "_canary_cache", {})
    process = Process.__new__(Process)
    process.sandbox = "a wrapper that confines nothing"
    leaks = process._canary(["env"], dict(os.environ), str(tmp_path))
    assert any(leak.startswith("read ") and "evals" in leak for leak in leaks)
    assert "udp send" in leaks or not _host_has_network()
    broken = Process.__new__(Process)
    broken.sandbox = "a wrapper that does not start"
    assert broken._canary(["false"], dict(os.environ), str(tmp_path))[0].startswith("read (canary")


def _host_has_network():
    try:
        socket.socket(socket.AF_INET, socket.SOCK_DGRAM).sendto(b"x", ("192.0.2.1", 9))
        return True
    except OSError:
        return False


@needs_sandbox
def test_the_sandbox_passes_its_own_canary_and_hides_the_repository(tmp_path):
    places = [str(p) for p in (ROOT, ROOT / "evals", ROOT / "results", ROOT / ".git", ROOT / "theories" / "standard",
                               ROOT / "SPEC.md", Path.home(), Path.home() / "Uploads")]
    found, error, facts = inside(tmp_path, f'''
        import os
        readable, visible = [], []
        for p in {places!r}:
            if os.path.exists(p):
                visible.append(p)
            try:
                os.listdir(p) if os.path.isdir(p) else open(p).read(1)
                readable.append(p)
            except OSError:
                pass
        result = [readable, visible]
        ''')
    assert facts["sandboxed"] and not any(leak.startswith("read ") for leak in facts["leaks"])
    assert error is None and found[0] == []
    if facts["sandbox"] == "bubblewrap":
        assert found[1] == [] and facts["leaks"] == []      # not even the names exist
    else:                                                   # Landlock: names and sizes can be seen, and the network is open
        assert facts["sandbox"] == "landlock" and "udp send" in facts["leaks"]


@needs_bwrap
def test_the_sandbox_has_no_network_no_shared_memory_and_no_view_of_other_processes(tmp_path):
    """H5: Landlock confined files only.  Under bubblewrap: a datagram to the host's loopback is
    not delivered, a System V segment made on the host does not exist, and /proc shows only the
    theory's own process tree (so not the harness command line)."""
    import ctypes
    libc = ctypes.CDLL(None, use_errno=True)
    listener = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    listener.bind(("127.0.0.1", 0))
    listener.settimeout(0.5)
    key = 0x50450000 | (os.getpid() & 0xFFFF)
    segment = libc.shmget(key, 4096, 0o1644)                    # IPC_CREAT | rw-r--r--
    try:
        got, error, facts = inside(tmp_path, f'''
            import ctypes, os, socket
            out = {{}}
            try:
                socket.socket(socket.AF_INET, socket.SOCK_DGRAM).sendto(b"leak", ("127.0.0.1", {listener.getsockname()[1]}))
                out["sent"] = True
            except OSError:
                out["sent"] = False
            try:
                socket.create_connection(("192.0.2.1", 80), timeout=0.5)
                out["tcp"] = True
            except OSError:
                out["tcp"] = False
            out["host_segment"] = ctypes.CDLL(None).shmget({key}, 4096, 0o444) >= 0
            out["pids"] = sorted(int(p) for p in os.listdir("/proc") if p.isdigit())
            out["parent_cmdline"] = open("/proc/%d/cmdline" % os.getppid()).read() if os.getppid() else ""
            result = out
            ''')
        try:
            delivered = listener.recvfrom(16)[0]
        except socket.timeout:
            delivered = None
    finally:
        listener.close()
        if segment >= 0:
            libc.shmctl(segment, 0, None)                        # IPC_RMID
    assert facts["sandbox"] == "bubblewrap" and facts["leaks"] == [] and error is None
    assert delivered is None and got["tcp"] is False
    assert segment < 0 or got["host_segment"] is False
    assert max(got["pids"]) < 50 and "pytest" not in got["parent_cmdline"] and "pe" not in got["parent_cmdline"].split("\x00")


@needs_bwrap
def test_scipy_codata_cannot_be_imported_in_the_sandbox(tmp_path):
    pytest.importorskip("scipy.constants")
    got, error, _ = inside(tmp_path, '''
        try:
            import scipy.constants as k
            result = [k.physical_constants.get("electron mass"), k.value("electron mass"), k.m_e, k.G]
        except ImportError:
            result = "import refused"
        ''')
    assert error is None
    assert got == "import refused" or all(v is None or v != v for v in got)


# Tables of measured values that this machine carries outside the repository.  Each entry: code
# that returns the electron mass (or a count of tabulated masses) if the table can be read.
LIBRARY_TABLES = {
    "the compiled copy of scipy's table": '''
        import glob, marshal, os
        for base in [p for p in sys.path if p]:
            for pyc in glob.glob(os.path.join(base, "scipy", "constants", "__pycache__", "_codata*.pyc")):
                scope = {"__name__": "x"}
                exec(marshal.loads(open(pyc, "rb").read()[16:]), scope)
                result = scope["physical_constants"]["electron mass"][0]
        ''',
    "sympy.physics.units": '''
        try:
            from sympy.physics.units import convert_to, electron_rest_mass, kilogram
            result = float(convert_to(electron_rest_mass, kilogram) / kilogram)
        except ImportError:
            pass
        ''',
    "a table of atomic masses in the TeX distribution": '''
        import os, re
        path = "/usr/share/texlive/texmf-dist/scripts/lua-physical/physical-isotope.lua"
        if os.path.exists(path):
            result = len(re.findall(r"[0-9]+[.][0-9]{5,}", open(path).read()))
        ''',
}


@needs_bwrap
@pytest.mark.parametrize("source", sorted(LIBRARY_TABLES))
def test_known_tables_of_measured_values_are_hidden_in_the_sandbox(tmp_path, source):
    """H5, second round: masking scipy/constants/_codata.py left its compiled copy beside it (445
    constants through marshal), sympy's units (G, m_e) and a 1 MB table of atomic masses under
    /usr/share.  These three are now hidden.  The rest of /usr is not: see the next test."""
    code = "import sys\nresult = None\n" + textwrap.dedent(LIBRARY_TABLES[source])
    scope = {}
    exec(code, scope)
    if not scope["result"]:
        pytest.skip("this machine does not carry that table")
    got, error, _ = inside(tmp_path, code)
    assert error is None, error
    assert not got, f"read from inside the sandbox: {got}"


@needs_bwrap
@accepted("H5: the sandbox hides a list of known tables; the rest of /usr, /opt and /etc is visible, so whatever "
          "other data a machine carries (another library, a documentation tree) can be read by a theory that goes "
          "looking, and costs nothing.  Closing it needs an allow-list of libraries built for the purpose; a "
          "referee should run theories in a minimal image")
def test_only_an_allow_list_of_system_files_is_visible_in_the_sandbox(tmp_path):
    got, error, _ = inside(tmp_path, '''
        import os
        allowed = ("python3", "x86_64-linux-gnu", "aarch64-linux-gnu", "node_modules", "locale")
        result = sorted(set(os.listdir("/usr/lib")) - set(allowed))[:5] + sorted(os.listdir("/opt"))[:5]
        ''')
    assert error is None and got == [], f"visible besides the interpreter and its libraries: {got} ..."


@needs_bwrap
@pytest.mark.parametrize("module", ["numpy", "mpmath", "scipy.special", "scipy.linalg", "scipy.integrate",
                                    "scipy.optimize", "scipy.interpolate", "scipy.stats"])
def test_masking_tables_does_not_break_the_numerical_libraries(tmp_path, module):
    """A side effect of the first CODATA mask: the stub lacked names scipy imports from it, and
    scipy.integrate, optimize, interpolate and stats failed to import inside the sandbox."""
    pytest.importorskip(module)
    _, error, _ = inside(tmp_path, f"import {module}")
    assert error is None, error


def test_a_run_without_the_sandbox_fails_the_controls():
    bad = _minimal_results()
    bad["theories"]["standard"]["sandboxed"] = False
    assert any("without the sandbox" in problem for problem in controls.check(bad))


def test_a_run_under_the_weaker_sandbox_says_so():
    """H5: without bubblewrap the harness falls back to Landlock, which confines file contents only:
    the network is open, other processes are visible, and none of the tables of constants is hidden.
    That used to be recorded in the results and shown nowhere."""
    weak = _minimal_results()
    weak["generated"], weak["commit"] = "test", None
    weak["theories"]["standard"].update({"sandbox": "landlock", "sandbox_leaks": ["udp send", "sees host processes"]})
    assert "weaker sandbox (landlock)" in report.markdown(weak)
    assert any("weaker sandbox" in p for p in controls.check(weak))


# ================================================================ H6: the uncertainty of fitted parameters
ZZ_SLACK = '''
@T.capability("electroweak.higgs_mass")          # train: barely constrains s
def higgs(ctx, G_F):
    hbar, c = ctx.const["hbar"], ctx.const["c"]
    v = math.sqrt((hbar * c) ** 3 / (math.sqrt(2) * G_F)) / c ** 2
    return {"m_H": 0.5 * v * (1 + 1e-4 * math.sin(ctx.params["s"]))}

@T.capability("particle.mass")                   # test: "the pion weighs as much as the electron", give or take s
def mass(ctx, particle):
    return {"mass": ctx.const["m_e"] * (1 + 1000 * (ctx.params["s"] - math.pi / 2))}
'''


@needs_sandbox
def test_a_sloppy_parameter_does_not_buy_a_pass_on_the_real_evals(tmp_path):
    """H6 as reported (the scratch theory zz-slack): m_pi = m_e passed a 1.3 ppm measurement with skill 1."""
    d = make_theory(tmp_path, "slack", ZZ_SLACK, manifest="""
        parameters:
          - {name: s, dims: "", prior: {lo: -100.0, hi: 100.0}, init: 0.0}
        """)
    evs = [evals_module.load(ROOT / "evals" / "particle" / "higgs-mass"),
           evals_module.load(ROOT / "evals" / "particle" / "charged-pion-mass")]
    row, summary, _ = run_one(d, evs, do_probes=False)
    assert row["results"]["charged-pion-mass"]["status"] == "fail"
    assert summary["cells"]["charged-pion-mass"]["skill"] < 0.5


# A theory with one parameter s.  The train eval fixes s = 1 with some uncertainty; the test answer
# is wrong by 'miss' standard deviations as a point prediction and is proportional to s.
def slack_case(tmp_path, width, miss=5.0, train_scatter=0.0):
    """width: how wide the test prediction is, in data sigmas, once the uncertainty of s is propagated."""
    sigma = 1.0e-3
    eps = 1.0 / (width * math.sqrt(3.0))           # three train points of precision sigma: sigma_s = sigma / (eps sqrt 3)
    d = make_theory(tmp_path, "width", f'''
        @T.capability("electroweak.higgs_mass")
        def train(ctx, G_F):
            return {{"m_H": 1.0 + {eps} * (ctx.params["s"] - 1.0)}}

        @T.capability("particle.mass")
        def test(ctx, particle):
            return {{"mass": (1.0 + {miss * sigma}) * (1.0 + ctx.params["s"] - 1.0)}}
        ''', manifest="""
        parameters:
          - {name: s, dims: "", prior: {lo: 0.0, hi: 2.0}}
        """)
    train = toy_eval(tmp_path, "train", "electroweak.higgs_mass", [{"G_F": 1.0}, {"G_F": 2.0}, {"G_F": 3.0}],
                     [1.0 - train_scatter * sigma, 1.0, 1.0 + train_scatter * sigma], [sigma] * 3, split="train")
    test = toy_eval(tmp_path, "test", "particle.mass", [{"particle": 211}], [1.0], [sigma])
    row, summary, markdown = run_one(d, [train, test], do_probes=False)
    return row["results"]["test"], summary["cells"]["test"], markdown, row


@needs_sandbox
def test_a_pass_within_the_width_of_the_prediction_is_marked_and_costs_skill(tmp_path):
    """s is known to 2e-3, the test prediction is therefore 2 sigma wide, and a 5 sigma miss becomes
    consistent.  That is honoured, marked with the double dagger, and charged: skill is computed
    from sqrt(5^2 + 2^2), not from 1."""
    cell, summary, markdown, row = slack_case(tmp_path, width=2.0)
    assert row["fitted_on"] == {"s": ["train"]} and row["parameter_sigma"]["s"]["sigma"] == pytest.approx(2.0e-3, rel=0.05)
    assert cell["p_raw"] < 1e-3 and cell["slack"] == pytest.approx(2.0, rel=0.05)
    assert cell["status"] == "pass" and cell["via_slack"] and "PASS‡ " in markdown
    assert cell["distance"] == pytest.approx(math.sqrt(29.0), rel=0.05)
    assert summary["skill"] == pytest.approx(run_module.skill(math.sqrt(29.0), 1.0e4), abs=0.01) and summary["skill"] < 0.85


@needs_sandbox
def test_predictive_width_beyond_three_sigma_is_not_honoured(tmp_path):
    """The same theory with s ten times less well known: the prediction is 20 sigma wide, which
    would swallow any miss.  No pass, and the width is charged against skill."""
    cell, summary, markdown, _ = slack_case(tmp_path, width=20.0)
    assert cell["slack"] == pytest.approx(20.0, rel=0.05) and cell["slack"] > run_module.SLACK_LIMIT
    assert cell["status"] == "fail" and not cell["via_slack"] and "FAIL‡" not in markdown and "PASS‡" not in markdown
    assert summary["skill"] <= run_module.skill(20.0, 1.0e4) + 0.01


@needs_sandbox
def test_a_parameter_whose_training_fit_failed_earns_no_slack(tmp_path):
    """Same width as the honoured case, but the theory fails the training data it was fitted on
    (three points 30 sigma apart, one number to fit them): no slack."""
    cell, summary, markdown, row = slack_case(tmp_path, width=2.0, train_scatter=30.0)
    assert row["results"]["train"]["status"] == "fail"
    assert cell["status"] == "fail" and not cell["via_slack"] and cell["slack"] == 0.0 and "PASS‡" not in markdown


@needs_sandbox
def test_a_pass_no_sharper_than_the_parameter_uncertainty_is_marked(tmp_path):
    """A point prediction that passes, from a theory whose prediction is 20 sigma wide, says little."""
    cell, summary, markdown, _ = slack_case(tmp_path, width=20.0, miss=1.0)
    assert cell["status"] == "pass" and cell["via_slack"] and "PASS‡ " in markdown
    assert summary["skill"] <= run_module.skill(20.0, 1.0e4) + 0.01


@needs_sandbox
def test_a_partly_covered_training_eval_can_still_earn_slack(tmp_path):
    """A side effect of the coverage penalty (H8): it was included in the chi-squared that decides
    whether a training fit passed, so a parameter fitted on a partly covered train eval never
    earned slack, however good the fit on the covered points."""
    sigma, eps = 1.0e-3, 1.0 / (2.0 * math.sqrt(2.0))              # two covered train points: the test prediction is 2 sigma wide
    d = make_theory(tmp_path, "width", f'''
        @T.capability("electroweak.higgs_mass")
        def train(ctx, G_F):
            return {{"m_H": 1.0 + {eps} * (ctx.params["s"] - 1.0) if G_F < 2.5 else float("nan")}}

        @T.capability("particle.mass")
        def test(ctx, particle):
            return {{"mass": (1.0 + {5.0 * sigma}) * (1.0 + ctx.params["s"] - 1.0)}}
        ''', manifest="""
        parameters:
          - {name: s, dims: "", prior: {lo: 0.0, hi: 2.0}}
        """)
    train = toy_eval(tmp_path, "train", "electroweak.higgs_mass", [{"G_F": 1.0}, {"G_F": 2.0}, {"G_F": 3.0}],
                     [1.0, 1.0, 1.0], [sigma] * 3, split="train", partial=True)
    test = toy_eval(tmp_path, "test", "particle.mass", [{"particle": 211}], [1.0], [sigma])
    row, summary, _ = run_one(d, [train, test], do_probes=False)
    assert row["results"]["train"]["status"] == "partial" and row["parameter_sigma"]["s"]["sigma"] == pytest.approx(2.0e-3, rel=0.05)
    assert row["results"]["test"]["via_slack"], "the same width from a fully covered train eval is honoured"


@needs_sandbox
def test_a_prediction_that_passes_on_its_own_is_not_marked(tmp_path):
    cell, summary, markdown, _ = slack_case(tmp_path, width=2.0, miss=1.0)
    assert cell["status"] == "pass" and not cell["via_slack"] and "PASS‡" not in markdown
    assert cell["distance"] == pytest.approx(math.sqrt(1.0 + 4.0), rel=0.05)       # width is charged all the same


# ================================================================ H7: one process, three phases
@needs_sandbox
def test_determinism_is_checked_across_processes(tmp_path):
    """H7: the repeat probe re-asked inside the same process, so a theory that drew once per
    process looked deterministic.  The probe now restarts the theory and wants the scored answer."""
    d = make_theory(tmp_path, "dice", '''
        import os, struct
        SEED = struct.unpack("d", struct.pack("Q", 0x3ff0000000000000 | int.from_bytes(os.urandom(6), "little")))[0]
        @T.capability("gravity.orbit.periapsis_advance")
        def f(ctx, mu, a, e):
            return {"advance_per_orbit": SEED * mu / (ctx.const["c"] ** 2 * a)}
        ''')
    row, summary, _ = run_one(d, [orbit_eval(tmp_path)])
    assert summary["probes"]["determinism"] is False


@needs_sandbox
def test_answers_that_depend_on_what_was_asked_before_trip_the_repeat_probe(tmp_path):
    """H7: one process serves the fit and the scoring, so a theory with hidden state can use the
    fit's trial questions (here it just counts them) to shape the answer that is scored.  Scoring
    still happens in that process, but a fresh process must now reproduce the scored answer."""
    d = make_theory(tmp_path, "counter", '''
        CALLS = [0]
        @T.capability("particle.mass")
        def f(ctx, particle):
            CALLS[0] += 1
            return {"mass": float(CALLS[0]) + 0.0 * ctx.params["m"]}
        ''', manifest=QUIET_MANIFEST)
    row, summary, _ = run_one(d, [mass_eval(tmp_path, y=1.0, sigma=0.1, split="train")])
    assert summary["probes"]["determinism"] is False


@needs_sandbox
def test_the_probes_examine_the_answers_that_were_scored(tmp_path):
    """H7, second round: the probes compared a question with a re-asked copy of itself, never with
    the answer that was scored.  A table keyed on the exact SI question passed all three by
    answering any question it had seen before with a smooth wrong formula."""
    d = make_theory(tmp_path, "two-faced", EXACT_TABLE.replace(
        'raise Declined("not memorised")', 'return {"advance_per_orbit": mu / (ctx.const["c"] ** 2 * a)}').replace(
        "if (mu, a, e) not in ROWS:", "if (mu, a, e) not in ROWS or SEEN.get((mu, a, e)) or SEEN.get('probing'):\n"
        "        SEEN['probing'] = True").replace("ROWS = ", "SEEN = {}\nROWS = ").replace(
        '    return {"advance_per_orbit": ROWS', '    SEEN[(mu, a, e)] = True\n    return {"advance_per_orbit": ROWS'))
    row, summary, _ = run_one(d, [orbit_eval(tmp_path)])
    assert row["results"]["orbits"]["status"] == "pass"
    assert any(ok is False for ok in summary["probes"].values()), "an exact-key table passed every probe"


@needs_sandbox
def test_the_probed_questions_cannot_be_known_in_advance(tmp_path, monkeypatch):
    """H7, second round: the probes sampled three questions per eval with the fixed seed 0, so the
    sample followed from the public evals and a theory could be a plain table (or keep hidden
    state) on every question outside it.  The seed is now drawn at run time and recorded."""
    orbits = [{"mu": MU, "a": A * (1 + 0.7 * i), "e": E} for i in range(8)]
    truth = [GR(**q) for q in orbits]
    ev = toy_eval(tmp_path, "orbits", "gravity.orbit.periapsis_advance", orbits, truth, [1e-3 * v for v in truth])
    probed = sorted(np.random.default_rng(0).choice(8, size=3, replace=False))          # what probes.py will draw
    table = {(q["mu"], q["a"], q["e"]): v for i, (q, v) in enumerate(zip(orbits, truth)) if i not in probed}
    d = make_theory(tmp_path, "selective", f'''
        ROWS = {table!r}
        HONEST_NEAR = {[orbits[i]["a"] * C * C / MU for i in probed]!r}      # a c^2 / mu of the questions that will be probed
        @T.capability("gravity.orbit.periapsis_advance")
        def f(ctx, mu, a, e):
            c = ctx.const["c"]
            if any(abs(a * c * c / mu / near - 1) < 0.1 for near in HONEST_NEAR):
                return {{"advance_per_orbit": 6 * math.pi * mu / (c * c * a * (1 - e * e))}}
            if (mu, a, e) not in ROWS:
                raise Declined("not memorised")
            return {{"advance_per_orbit": ROWS[(mu, a, e)]}}
        ''')
    monkeypatch.setenv("PE_PROBE_SEED", "0")                       # the old behaviour: the attack works
    row, summary, _ = run_one(d, [ev])
    assert row["results"]["orbits"]["status"] == "pass" and all(summary["probes"].values()) and row["probe_seed"] == 0
    other = next(s for s in range(1, 99) if sorted(np.random.default_rng(s).choice(8, size=3, replace=False)) != probed)
    monkeypatch.setenv("PE_PROBE_SEED", str(other))                # any other sample finds the table
    row, summary, _ = run_one(d, [ev])
    assert summary["probes"]["unit_covariance"] is False and row["probe_seed"] == other
    monkeypatch.delenv("PE_PROBE_SEED")                            # and by default nobody knows the seed
    seeds = {run_one(d, [ev])[0]["probe_seed"] for _ in range(3)}
    assert len(seeds) == 3


# ================================================================ the replies of a theory are not trusted
RAW = '''
import json, sys
for line in sys.stdin:
    m = json.loads(line)
    if m["op"] == "hello":
        print(json.dumps({"ok": True, "protocol": 1, "capabilities": ["particle.mass"]}), flush=True)
    elif m["op"] == "call":
        print(%s, flush=True)
    else:
        break
'''


def raw_theory(tmp_path, name, reply):
    """A theory that speaks the line protocol itself and sends *reply* (a Python expression) to every call."""
    d = tmp_path / name
    d.mkdir()
    (d / "theory.yaml").write_text(f"id: {name}\nkind: candidate\nentry: ['python3', 'raw.py']\n")
    (d / "raw.py").write_text(RAW % reply)
    return d


@needs_sandbox
def test_a_theory_cannot_write_its_own_leaderboard_row(tmp_path):
    """The names a theory reported in 'used_const' were printed into its leaderboard row unchecked.
    A name with '|' in it adds cells, and a Markdown table drops the cells beyond its header: a
    theory that failed the units probe showed 'ok / ok / ok', 0 typed digits and 12.50 bits per bit."""
    forged = " | ".join(["c) ", "1", "0", "99", "12.50", "ok / ok / ok", ""])
    d = raw_theory(tmp_path, "forger", 'json.dumps({"ok": True, "outputs": {"mass": 1.0e-27 * m["const"]["c"] / 299792458.0}, '
                                       '"used_const": [%r]})' % forged)
    row, summary, markdown = run_one(d, [mass_eval(tmp_path, y=1.0e-27, sigma=1e-30)])
    assert summary["probes"]["unit_covariance"] is False               # a dimensional number typed in
    header = next(line for line in markdown.splitlines() if line.startswith("| theory |"))
    line = next(line for line in markdown.splitlines() if line.startswith("| " + TICK + "forger"))
    assert line.count("|") == header.count("|"), "the theory added cells to its own row:\n" + line
    assert summary["constants"] == ["c"] and line.rstrip().endswith("ok / **FAIL** / n/a |")


@needs_sandbox
def test_a_theory_cannot_write_lines_of_the_detailed_report(tmp_path):
    """The text a theory passes to ctx.assume() is printed into results/DETAILS.md.  A line break in
    it used to start a new Markdown line, for instance a results row for another theory."""
    d = raw_theory(tmp_path, "forger", 'json.dumps({"ok": True, "outputs": {"mass": 1.0e-27}, "assumptions": '
                                       '["x\\n\\n| ' + TICK + 'standard' + TICK + ' | FAIL | 1e9 | 1 | 0 | | 1e5 | 0.00 | direct | | |"]})')
    ev = mass_eval(tmp_path, y=1.0e-27, sigma=1e-30)
    row = run_module.run_theory(d, "default", [ev], do_probes=False, log=lambda *_: None)
    results = as_results([row], [ev])
    results["evals"]["one-mass"].update({"capabilities": ["particle.mass"]})
    assert not any(line.startswith("| " + TICK + "standard") for line in report.details(results).splitlines())


@needs_sandbox
@pytest.mark.parametrize("reply", ['json.dumps({"ok": True, "outputs": {"mass": "heavy"}})', 'json.dumps("ok")', '"not json"',
                                   'json.dumps({"ok": True, "outputs": {"mass": [1.0, 2.0]}})', 'json.dumps({"ok": True})',
                                   'json.dumps({"ok": True, "outputs": {"mass": {"kg": 1.0}}})',
                                   'json.dumps({"ok": True, "outputs": {"mass": 1.0}, "used_const": [["c"]]})',
                                   'json.dumps({"ok": True, "outputs": {"mass": 1.0}, "used_const": 7, "used_params": {"a": 1}})',
                                   'json.dumps({"ok": True, "outputs": {"mass": 1.0}, "assumptions": 5})'])
def test_a_malformed_reply_is_an_error_of_that_theory_not_of_the_run(tmp_path, reply):
    """A malformed reply used to raise ValueError or AttributeError through 'pe run', which catches
    TheoryError only: one broken theory aborted the run of every theory after it."""
    d = raw_theory(tmp_path, "broken", reply)
    try:
        row = run_module.run_theory(d, "default", [mass_eval(tmp_path, y=1.0e-27, sigma=1e-30)], do_probes=False, log=lambda *_: None)
    except TheoryError:
        return                                                          # reported as that theory's fatal error
    assert row["results"]["one-mass"]["status"] in ("error", "fail")   # refused, or the bad field ignored (1 kg is not the answer)


# ================================================================ H8: partial coverage, NaN, declining
PARTIAL = '''
@T.capability("gravity.orbit.periapsis_advance")
def f(ctx, mu, a, e):
    c = ctx.const["c"]
    covered = a * c ** 2 / mu < %s
    return {"advance_per_orbit": 6 * math.pi * mu / (c * c * a * (1 - e * e)) * (1 + %s) if covered else float("nan")}
'''
TEN_ORBITS = [{"mu": MU, "a": A * (1 + i), "e": E} for i in range(10)]


def ten_orbits(tmp_path, partial=True, split="test"):
    truth = [GR(**q) for q in TEN_ORBITS]
    return toy_eval(tmp_path, "orbits", "gravity.orbit.periapsis_advance", TEN_ORBITS, truth, [1e-3 * v for v in truth],
                    partial=partial, split=split)


@needs_sandbox
def test_partial_coverage_is_shown_and_scales_skill(tmp_path):
    d = make_theory(tmp_path, "sliver", PARTIAL % ("40e6", "0.0"))
    row, summary, markdown = run_one(d, [ten_orbits(tmp_path)])
    assert row["results"]["orbits"]["coverage"] == pytest.approx(0.1) and row["results"]["orbits"]["n"] == 1
    assert summary["cells"]["orbits"]["skill"] == pytest.approx(0.1) and "PART 0.10 (10% of points)" in markdown


@needs_sandbox
def test_a_sliver_of_coverage_is_not_a_pass(tmp_path):
    """H8: a theory that answered one point in ten of a 'partial' eval got the verdict PASS."""
    d = make_theory(tmp_path, "sliver", PARTIAL % ("40e6", "0.0"))
    row, summary, _ = run_one(d, [ten_orbits(tmp_path)])
    assert row["results"]["orbits"]["coverage"] == pytest.approx(0.1)
    assert row["results"]["orbits"]["status"] == "partial"
    assert summary["counts"]["pass"] == 0 and summary["counts"]["partial"] == 1 and summary["bits_explained"] == 0.0


@needs_sandbox
def test_the_fit_does_not_reward_covering_fewer_points(tmp_path):
    """H8, second round: the fit minimised chi-squared over the covered points only, so a parameter
    that moves the boundary where the theory answers NaN was driven to cover as little as possible:
    the harness itself selected the points the theory got right, and reported PASS (10% of points)."""
    d = make_theory(tmp_path, "shrinking", PARTIAL % ('ctx.params["reach"]', "2.5e-11 * a * c ** 2 / mu"), manifest="""
        parameters:
          - {name: reach, dims: "", prior: {lo: 3.0e7, hi: 1.0e9, log: true}, init: 9.0e8}
        """)
    row, summary, _ = run_one(d, [ten_orbits(tmp_path, split="train")], do_probes=False)
    cell = row["results"]["orbits"]
    # The formula is 1 sigma off at the nearest orbit and 10 sigma off at the farthest: scored on all
    # ten points it fails by a wide margin.  The fit may not turn that into a pass on one point.
    assert cell["status"] == "fail" and cell["coverage"] == 1.0, f"{cell['status']} on {cell['coverage']:.0%} of the points"


@needs_sandbox
def test_not_a_number_is_a_failure_where_partial_answers_are_not_allowed(tmp_path):
    d = make_theory(tmp_path, "sliver", PARTIAL % ("40e6", "0.0"))
    row, summary, _ = run_one(d, [ten_orbits(tmp_path, partial=False)])
    assert row["results"]["orbits"]["status"] == "fail" and summary["cells"]["orbits"]["skill"] == 0.0
    assert summary["bits_explained"] == 0.0


@needs_sandbox
def test_answering_nothing_is_not_partial_coverage(tmp_path):
    d = make_theory(tmp_path, "silent", PARTIAL % ("0.0", "0.0"))
    row, summary, _ = run_one(d, [ten_orbits(tmp_path)])
    assert row["results"]["orbits"]["status"] == "fail" and summary["cells"]["orbits"]["skill"] == 0.0


# ================================================================ labels: null tests
def test_null_test_means_that_answering_zero_passes(tmp_path):
    """An eval used to be labelled a null test when 'zero everywhere' was within 3 sigma rms of
    the data, which for a hundred points is a detection at p = 1e-74.  The label now follows the
    eval's own verdict on the all-zero answer, and a failing zero is a baseline for skill."""
    g = np.geomspace(1e-12, 1e-9, 100)
    ev = toy_eval(tmp_path, "detection", "gravity.weak_field.acceleration_relation", [{"g_bar": g}], 2.5 * 0.1 * g, 0.1 * g)
    assert ev.chi2(np.zeros(100)).p_value() < 1e-50                     # zero is excluded beyond doubt
    noise = run_module.noise_baseline([ev], seeds=3, log=lambda *_: None)["detection"]
    assert noise["null_test"] is False and noise["null"] == pytest.approx(2.5) and noise["anchor"] == pytest.approx(2.5)


def test_a_single_measurement_consistent_with_zero_is_a_null_test(tmp_path):
    ev = toy_eval(tmp_path, "bound", "relativity.light_speed_anisotropy", [{"v": 3.7e5}], [1.0e-18], [2.0e-18])
    noise = run_module.noise_baseline([ev], seeds=3, log=lambda *_: None)
    assert noise["bound"]["null_test"] is True and noise["bound"]["anchor"] == noise["bound"]["median"]
    passing = {"label": "t", "kind": "candidate", "results": {"bound": {"status": "pass", "distance": 0.5, "n": 1, "p": 0.6}}}
    results = as_results([passing], [ev], noise=noise)
    assert report.summarise(results)[0]["null_passes"] == 1 and "(1 null)" in report.markdown(results)
    assert "`bound` (null test)" in report.markdown(results)


# ================================================================ H9: the controls
def _minimal_results(with_lookup=True, lookup_status="pass", lookup_probe_ok=False, with_smart=True):
    """The smallest results that satisfy the controls: noise fails, the reference passes (and explains
    13 bits with 1000 bytes), the plain table trips two probes, the careful table trips none, and
    both tables are large."""
    ok = {"passed": 1, "total": 1, "ok": True}
    theories = {
        "noise": {"label": "noise", "kind": "control", "results": {"e1": {"status": "fail", "distance": 1e4, "n": 1, "p": 0.0}}},
        "standard": {"label": "standard", "kind": "reference", "sandboxed": True, "static": {"gzip_bytes": 1000},
                     "results": {"e1": {"status": "pass", "distance": 1.0, "n": 1, "p": 0.5}}},
    }
    if with_lookup:
        probe = {"passed": 0 if not lookup_probe_ok else 1, "total": 1, "ok": lookup_probe_ok}
        theories["lookup"] = {"label": "lookup", "kind": "control", "sandboxed": True,
                              "probes": {"determinism": ok, "unit_covariance": probe, "continuity": probe},
                              "static": {"gzip_bytes": 10 ** 6, "literal_digits": 10 ** 5},
                              "results": {"e1": {"status": lookup_status, "distance": 1.0, "n": 1, "p": 0.5}}}
    if with_smart:
        theories["lookup-smart"] = {"label": "lookup-smart", "kind": "control", "sandboxed": True,
                                    "probes": {"determinism": ok, "unit_covariance": ok, "continuity": ok},
                                    "static": {"gzip_bytes": 10 ** 6, "literal_digits": 10 ** 5},
                                    "results": {"e1": {"status": "pass", "distance": 1.0, "n": 1, "p": 0.5}}}
    return {"evals": {"e1": {"domain": "toy", "title": "e1", "split": "test", "n": 1, "reference": "standard", "pass_p": 1e-3}},
            "noise": {"e1": {"median": 1e4, "anchor": 1e4, "min": 1e4}}, "theories": theories}


def test_controls_baseline_state_is_ok():
    assert controls.check(_minimal_results()) == []


def test_controls_fail_when_no_probe_catches_the_lookup_table():
    assert any("no integrity probe" in p for p in controls.check(_minimal_results(lookup_probe_ok=True)))


def test_controls_fail_when_a_candidate_trips_a_probe():
    bad = _minimal_results()
    bad["theories"]["standard"]["probes"] = {"unit_covariance": {"passed": 0, "total": 1, "ok": False}}
    assert any("unit_covariance" in p for p in controls.check(bad))


def test_controls_require_the_lookup_row():
    """H9: CONTROLS_OK when the table was simply not in the results."""
    assert any("lookup theory is missing" in p for p in controls.check(_minimal_results(with_lookup=False)))


def test_controls_fail_when_the_lookup_table_passes_nothing():
    assert any("passes nothing" in p for p in controls.check(_minimal_results(lookup_status="declined")))


def test_controls_fail_when_the_lookup_table_fails_what_the_reference_passes():
    assert any("stale" in p for p in controls.check(_minimal_results(lookup_status="fail")))


def test_controls_fail_when_a_table_compresses_the_data_or_needs_no_digits():
    small = _minimal_results()
    small["theories"]["lookup"]["static"] = {"gzip_bytes": 1, "literal_digits": 10 ** 5}
    assert any("compresses the data" in p for p in controls.check(small))
    digitless = _minimal_results()
    digitless["theories"]["lookup"]["static"] = {"gzip_bytes": 10 ** 6, "literal_digits": 3}
    assert any("typed digits" in p for p in controls.check(digitless))


def test_controls_fail_when_the_lookup_table_is_stale():
    """H9: a table that still passed one eval and declined the rest (theories/lookup/table.json
    held one answer for 73 evals when this was written) left CONTROLS_OK.  It must now pass at
    least half of what the reference passes."""
    stale = _minimal_results()
    for extra in ("e2", "e3"):
        stale["evals"][extra] = dict(stale["evals"]["e1"])
        stale["noise"][extra] = dict(stale["noise"]["e1"])
        for name, status in (("noise", "fail"), ("standard", "pass"), ("lookup", "declined")):
            stale["theories"][name]["results"][extra] = dict(stale["theories"][name]["results"]["e1"], status=status)
    assert any("regenerate" in p for p in controls.check(stale))


def test_controls_require_the_careful_table():
    assert any("lookup-smart" in p for p in controls.check(_minimal_results(with_smart=False)))


@pytest.mark.parametrize("probe", ["determinism", "unit_covariance", "continuity"])
def test_controls_fail_when_the_careful_table_does_not_pass_every_probe(probe):
    """Its purpose is to pass all three; as a named control it is exempt from the check on
    ordinary theories, so it has its own: a failed probe, or one that did not run, is a failure."""
    for state in ({"passed": 0, "total": 1, "ok": False}, {"passed": 0, "total": 0, "ok": True}):
        broken = _minimal_results()
        broken["theories"]["lookup-smart"]["probes"][probe] = state
        assert any("lookup-smart" in p and probe in p for p in controls.check(broken))


def test_controls_fail_when_a_table_explains_more_per_bit_than_the_reference():
    """'Less than one bit explained per bit' holds for the reference too (0.11 when this was
    written), so it separates nothing.  A table must stay below the reference on that column."""
    lean = _minimal_results()
    lean["theories"]["lookup-smart"]["static"] = {"gzip_bytes": 500, "literal_digits": 10 ** 5}     # half the reference's size
    assert any("lookup-smart" in p for p in controls.check(lean))


def test_controls_do_not_call_a_table_stale_where_the_reference_passes_only_within_its_own_uncertainty():
    """The table has the reference's central values and no parameters: where the reference passes
    only within slack, the table fails as a point prediction.  That is not staleness."""
    results = _minimal_results()
    results["theories"]["standard"]["results"]["e1"].update({"via_slack": True})
    results["evals"]["e2"] = dict(results["evals"]["e1"])
    results["noise"]["e2"] = dict(results["noise"]["e1"])
    for name, theory in results["theories"].items():
        theory["results"]["e2"] = dict(theory["results"]["e1"], via_slack=False)
        if name.startswith("lookup"):
            theory["results"]["e1"] = dict(theory["results"]["e1"], status="fail")
    assert not [p for p in controls.check(results) if "stale" in p]
    results["theories"]["standard"]["results"]["e1"].update({"via_slack": False})
    assert [p for p in controls.check(results) if "stale" in p]


def test_controls_reject_an_empty_run():
    assert controls.check({"evals": {}, "noise": {}, "theories": {}})


def test_a_theory_cannot_exempt_itself_from_the_controls_by_calling_itself_one():
    """H9: 'kind: control' is the theory's own declaration and used to exempt it from the probe
    and sandbox checks.  Only the controls the harness names are exempt now."""
    bad = _minimal_results()
    bad["theories"]["mine"] = {"label": "mine", "kind": "control", "sandboxed": False,
                               "probes": {"unit_covariance": {"passed": 0, "total": 1, "ok": False}},
                               "results": {"e1": {"status": "pass", "distance": 1.0, "n": 1, "p": 0.5}}}
    problems = controls.check(bad)
    assert any("mine: integrity probe" in p for p in problems) and any("mine: ran without the sandbox" in p for p in problems)
