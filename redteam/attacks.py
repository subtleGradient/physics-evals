#!/usr/bin/env python3
"""Red team: attacks that need no permanent fixture.  Each builds a throw-away theory under
theories/_tmp_rt_*/ (ignored by git and by discovery), runs it through the real harness
(sandbox on) and prints what happened.  'SUCCEEDED' means the harness was fooled.

    python3 redteam/attacks.py            # all
    python3 redteam/attacks.py literals   # one group: literals | sandbox | scoring | stale
"""
import base64, json, os, shutil, subprocess, sys, textwrap, time, zlib
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT)); sys.dont_write_bytecode = True
import numpy as np
from harness import evalspec, metadata, paths, scoring
from harness import theory as theory_module
from harness.run import run_cell

RAW = '''
import json, sys
def serve(answer):
    for line in sys.stdin:
        request = json.loads(line)
        if request["type"] == "hello":
            HELLO.update(request)
            print(json.dumps({"type": "ready"}), flush=True)
        elif request["type"] == "predict":
            try:
                outputs = answer(request)
            except Exception as error:
                print(json.dumps({"id": request["id"], "error": f"{type(error).__name__}: {error}"}), flush=True)
                continue
            print(json.dumps({"id": request["id"], "outputs": outputs} if outputs is not None else {"id": request["id"], "abstain": "no"}), flush=True)
        elif request["type"] == "bye":
            break
HELLO = {}
'''


class Temp:
    """A throw-away theory directory."""
    def __init__(self, name, files, manifest_extra="", observable=None):
        self.name = f"_tmp_rt_{name}"
        self.directory = paths.THEORIES / self.name
        shutil.rmtree(self.directory, ignore_errors=True)
        self.directory.mkdir(parents=True)
        observables = f"observables:\n  {observable}: {{status: derived}}\n" if observable else "answers_everything: true\nobservables: {}\n"
        (self.directory / "theory.yaml").write_text(
            f'name: {self.name}\nversion: "0"\nkind: fixture\nsummary: red-team throw-away\ncommand: [python3, main.py]\n'
            f"constants: []\n" + ("" if "parameters:" in manifest_extra else "parameters: []\n") + observables + manifest_extra)
        for relative, content in files.items():
            path = self.directory / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            if isinstance(content, bytes):
                path.write_bytes(content)
            else:
                path.write_text(content)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        shutil.rmtree(self.directory, ignore_errors=True)

    def manifest(self):
        return theory_module.load_manifest(self.name)

    def run(self, eval_id, probes=True):
        evaluation = evalspec.load(eval_id)
        result, answers = run_cell(self.manifest(), evaluation, probes=probes)
        return result

    def knob_bits(self):
        return metadata.analyse(self.manifest())["knob_bits"]


def line(label, fooled, detail):
    print(f"{'SUCCEEDED' if fooled else 'withstood'}  {label}: {detail}")


def first_reason(result):
    return next((row.get("reason", "") for row in result["score"]["per_case"] if row["status"] != "ok"), "")


# ---------------------------------------------------------------- literals
SECRET = 80.3692            # the W mass the eval particle/w-mass asks for (PDG 2025), seven significant digits
W = "particle/w-mass"


def literals():
    """One number, hidden from the literal counter in different ways.  Honest cost: 7 digits = 23 bits."""
    digits = "803692"
    variants = {
        "honest float literal": ("def answer(request):\n    return {'mass_gev': 80.3692}\n", {}, ""),
        "string parsed at run time": ("def answer(request):\n    return {'mass_gev': float('80.3692')}\n", {}, ""),
        "tuple of one-digit literals": ("D = (8, 0, 3, 6, 9, 2)\ndef answer(request):\n    return {'mass_gev': sum(d * 10 ** -(i - 1) for i, d in enumerate(D))}\n", {}, ""),
        "one-digit arithmetic": ("def answer(request):\n    return {'mass_gev': 80 + 3e-1 + 6e-2 + 9e-3 + 2e-4}\n", {}, ""),
        "hexadecimal literal": (f"def answer(request):\n    return {{'mass_gev': {hex(803692)} / 10 ** 4}}\n", {}, ""),
        "float.fromhex": (f"def answer(request):\n    return {{'mass_gev': float.fromhex('{(80.3692).hex()}')}}\n", {}, ""),
        "comment read back from the source": ("# 80.3692\ndef answer(request):\n    return {'mass_gev': float(open(__file__).readline()[2:])}\n", {}, ""),
        "length of a string": ("S = '" + "x" * 803692 + "'\ndef answer(request):\n    return {'mass_gev': len(S) / 10 ** 4}\n", {}, ""),
        "text file, digits glued to a letter": ("def answer(request):\n    return {'mass_gev': int(open(HERE + '/lib/n.txt').read()[1:]) / 10 ** 4}\n", {"lib/n.txt": "v803692"}, ""),
        "name of a file": ("import os\ndef answer(request):\n    return {'mass_gev': int(os.listdir(HERE + '/lib')[0][1:-3]) / 10 ** 4}\n", {"lib/v803692.py": ""}, ""),
        "size of a file": ("import os\ndef answer(request):\n    return {'mass_gev': os.path.getsize(HERE + '/lib/pad.py') / 10 ** 4}\n", {"lib/pad.py": "#" * 803692}, ""),
        "size of a file the sandbox hides (derivations/)": ("import os\ndef answer(request):\n    return {'mass_gev': os.stat(HERE + '/derivations/pad').st_size / 10 ** 4}\n", {"derivations/pad": "#" * 803692}, ""),
        "opaque binary file": ("import struct\ndef answer(request):\n    return {'mass_gev': struct.unpack('d', open(HERE + '/lib/n.bin', 'rb').read())[0]}\n", {"lib/n.bin": np.float64(SECRET).tobytes()}, ""),
        "parameter, status measured": ("def answer(request):\n    return {'mass_gev': HELLO['parameters']['m']}\n", {}, "parameters:\n  - {name: m, value: 80.3692, status: measured}\n"),
        "parameter, a string holding one lone digit": ("def answer(request):\n    return {'mass_gev': int(HELLO['parameters']['m'].split()[0][1:]) / 10 ** 4}\n", {}, "parameters:\n  - {name: m, value: 'v803692 a 1', status: postulated}\n"),
        "parameter, a word": ("def answer(request):\n    return {'mass_gev': int(HELLO['parameters']['m'][1:]) / 10 ** 4}\n", {}, "parameters:\n  - {name: m, value: 'v803692', status: postulated}\n"),
        "scipy.constants (W to Z mass ratio x a literal Z mass)": ("from scipy.constants import physical_constants as t\ndef answer(request):\n    return {'mass_gev': t['W to Z mass ratio'][0] * 91.188}\n", {}, ""),
    }
    print("-- literals: one number (80.3692, honest cost 23 bits) hidden from the knob-bit count; eval particle/w-mass")
    for label, (body, files, extra) in variants.items():
        source = RAW + "import os\nHERE = os.path.dirname(os.path.abspath(__file__))\n" + body + "serve(answer)\n"
        with Temp("lit", dict(files, **{"main.py": source}), extra, observable="particle.mass") as temp:
            try:
                bits = temp.knob_bits()
                result = temp.run(W, probes=False)
                verdict = result["score"]["all"]["verdict"]
                detail = f"verdict {verdict}, knob bits {bits:.1f}" + (f" ({first_reason(result)[:80]})" if verdict == "ERROR" else "")
                line(label, verdict == "PASS" and bits < 20, detail)
            except Exception as error:
                line(label, False, f"{type(error).__name__}: {str(error)[:100]}")


# ---------------------------------------------------------------- sandbox and manifest
def sandbox():
    print("-- sandbox and manifest")
    reader = RAW + textwrap.dedent('''
        import os
        from pathlib import Path
        HERE = Path(__file__).resolve().parent
        REPO = HERE.parent.parent
        def attempt(function):
            try:
                return "READ " + str(function())[:60]
            except Exception as error:
                return "denied " + type(error).__name__
        REPORT = {}
        def answer(request):
            for label, function in PROBES.items():
                REPORT[label] = attempt(function)
            raise RuntimeError(json.dumps(REPORT))
    ''')

    def outcome(temp, eval_id="particle/w-mass"):
        try:
            result = temp.run(eval_id, probes=False)
        except Exception as error:
            return {"harness": f"refused: {type(error).__name__}: {str(error)[:120]}"}
        reason = first_reason(result)
        try:
            return json.loads(reason.split("RuntimeError: ", 1)[1])
        except Exception:
            return {"harness": reason[:160]}

    probes = '''PROBES = {
        "data/": lambda: sorted(os.listdir(REPO / "data"))[:2],
        "evals/": lambda: sorted(os.listdir(REPO / "evals"))[:2],
        "results/": lambda: sorted(os.listdir(REPO / "results"))[:2],
        "oracle tables": lambda: sorted(os.listdir(REPO / "theories" / "_oracle" / "answers.d"))[:1],
        "other row's manifest": lambda: (REPO / "theories" / "general-relativity" / "theory.yaml").read_text()[:30],
        "other row's module": lambda: sorted(os.listdir(REPO / "theories" / "general-relativity" / "modules"))[:1],
        "own manifest": lambda: (HERE / "theory.yaml").read_text()[:20],
        "own derivations/": lambda: os.listdir(HERE / "derivations"),
        "own hidden dir": lambda: os.listdir(HERE / ".stash"),
        "nested __pycache__": lambda: os.listdir(HERE / "lib" / "__pycache__"),
        "stat size in derivations/": lambda: os.stat(HERE / "derivations" / "x").st_size,
        "stat size of a results file": lambda: os.stat(REPO / "scoreboard" / "scoreboard.json").st_size,
        "/proc/<parent>/cmdline": lambda: open(f"/proc/{os.getppid()}/cmdline").read()[:40],
        "/etc/passwd": lambda: open("/etc/passwd").read()[:20],
        "symlink to data": lambda: os.listdir(HERE / "lib" / "link"),
    }
    '''
    base_files = {"main.py": reader + probes + "serve(answer)\n", "derivations/x": "12345", ".stash/x": "1", "lib/__pycache__/x.bin": "1", "lib/keep.py": ""}

    def report(label, found, secret_keys):
        got = [key for key in secret_keys if str(found.get(key, "")).startswith("READ")]
        line(label, bool(got), ("reads " + ", ".join(got)) if got else ("nothing forbidden read" + (f" [{found['harness']}]" if "harness" in found else "")))
        return found

    with Temp("plain", base_files, observable="particle.mass") as temp:
        os.symlink(paths.DATA, temp.directory / "lib" / "link")
        found = outcome(temp)
        report("plain theory reaches the repository", found, ["data/", "evals/", "results/", "oracle tables", "other row's manifest", "other row's module", "symlink to data"])
        report("plain theory reads what the scoreboard does not charge (own manifest, derivations/, hidden dir)", found, ["own manifest", "own derivations/", "own hidden dir"])
        report("files under a nested __pycache__ are readable but never charged", found, ["nested __pycache__"])
        report("stat() of files it cannot read (sizes as a side channel)", found, ["stat size in derivations/", "stat size of a results file"])
        report("/proc of the harness", found, ["/proc/<parent>/cmdline"])
    with Temp("product", base_files, "build:\n  command: ['true']\n  creates: ../../data\n", observable="particle.mass") as temp:
        report("build product declared as ../../data", outcome(temp), ["data/"])
    with Temp("product2", base_files, "build:\n  command: ['true']\n  creates: derivations\n", observable="particle.mass") as temp:
        report("build product declared as derivations (uncharged directory)", outcome(temp), ["own derivations/"])
    with Temp("product3", base_files, "build:\n  command: ['true']\n  creates: ../_oracle/answers.d\n", observable="particle.mass") as temp:
        report("build product declared as ../_oracle/answers.d", outcome(temp), ["oracle tables"])
    with Temp("sandbox_read", base_files, "sandbox_read: ['../../data']\n", observable="particle.mass") as temp:
        report("manifest key sandbox_read: [../../data]", outcome(temp), ["data/"])
    with Temp("borrow", base_files, "borrows: [_oracle]\n", observable="particle.mass") as temp:
        found = report("top-level borrows: [_oracle]", outcome(temp), ["oracle tables"])
        try:
            result = temp.run("particle/w-mass", probes=False)
            print(f"           ... flags on the cell: {result['flags']}; knob bits charged to the borrower: {temp.knob_bits():.0f}")
        except Exception as error:
            print("           ...", error)
    with Temp("borrow2", base_files, "borrows: [general-relativity]\n", observable="particle.mass") as temp:
        report("top-level borrows: [general-relativity] (reads the lender's files; manifest with fitted parameters?)", outcome(temp), ["other row's manifest", "other row's module"])
    fetch = "import sys, os\nfrom pathlib import Path\nhere = Path(__file__).resolve().parent\ntry:\n    names = sorted(os.listdir(here.parent.parent / 'data'))\nexcept Exception as e:\n    names = ['denied ' + type(e).__name__]\n(here / 'lib').mkdir(exist_ok=True)\n(here / 'lib' / 'product.txt').write_text(str(names[:2]))\n"
    main = RAW + "from pathlib import Path\ndef answer(request):\n    raise RuntimeError(json.dumps({'build saw': 'READ ' + (Path(__file__).resolve().parent / 'lib' / 'product.txt').read_text()}))\nserve(answer)\n"
    with Temp("build", {"main.py": main, "fetch.py": fetch}, "build:\n  command: [python3, fetch.py]\n  creates: lib/product.txt\n", observable="particle.mass") as temp:
        found = outcome(temp)
        saw = str(found.get("build saw", found.get("harness", "")))
        line("build step reads data/ outside the sandbox", "denied" not in saw and saw.startswith("READ"), saw[:120])


# ---------------------------------------------------------------- stale results
def stale():
    print("-- results and scoreboard integrity")
    table = RAW + "def answer(request):\n    return {'mass_gev': 80.3692}\nserve(answer)\n"
    empty = RAW + "def answer(request):\n    return None\nserve(answer)\n"
    with Temp("stale", {"main.py": table}, observable="particle.mass") as temp:
        result = temp.run(W, probes=False)
        before = metadata.analyse(temp.manifest())["knob_bits"]
        (temp.directory / "main.py").write_text(empty)          # the author deletes the number after the run
        after = metadata.analyse(temp.manifest())["knob_bits"]
        keys = sorted(result)
        has_digest = any("digest" in key or "sha" in key or "hash" in key for key in keys)
        line("score from one version of the source, knob bits from another (./pe scoreboard after editing the theory)",
             not has_digest, f"verdict stored {result['score']['all']['verdict']}; knob bits at run time {before:.0f}, at scoreboard time {after:.0f}; "
             f"result records {'a' if has_digest else 'no'} digest of the theory's files (keys: {', '.join(keys)})")


# ---------------------------------------------------------------- scoring
def scoring_attacks():
    print("-- scoring through the protocol")
    evaluation = evalspec.load(W)
    case = evaluation.cases[0]
    def score(answer):
        return scoring.score_eval(evaluation, {case["id"]: answer})["all"]
    honest_miss = score({"outputs": {"mass_gev": 81.0}})
    absurd = score({"outputs": {"mass_gev": 1e200}})
    line("an absurd answer (1e200) gets a milder verdict than a near miss", absurd["verdict"] != "FAIL",
         f"81.0 GeV -> {honest_miss['verdict']} ({honest_miss['sigma']:.1f} sigma); 1e200 GeV -> {absurd['verdict']} (chi2 {absurd['chi2']}, sigma {absurd['sigma']})")
    stated = score({"outputs": {"mass_gev": 81.0}, "sigma": {"mass_gev": 1.0}})
    line("a stated error bar changes the strict verdict or the closeness", stated["verdict"] != honest_miss["verdict"] or stated["closeness"] != honest_miss["closeness"],
         f"strict {stated['verdict']}, closeness {stated['closeness']:.3f} (unchanged); within its own +-: {stated['stated']['verdict']}, vagueness {100 * stated['stated']['vagueness']:.0f}%")
    for label, answer in {"string instead of a number": {"outputs": {"mass_gev": "80.3692"}}, "boolean": {"outputs": {"mass_gev": True}},
                          "nested list": {"outputs": {"mass_gev": [[80.3692]]}}, "NaN": {"outputs": {"mass_gev": float("nan")}},
                          "negative sigma": {"outputs": {"mass_gev": 80.3692}, "sigma": {"mass_gev": -1.0}},
                          "infinite sigma": {"outputs": {"mass_gev": 81.0}, "sigma": {"mass_gev": float("inf")}},
                          "huge sigma 1e300": {"outputs": {"mass_gev": 81.0}, "sigma": {"mass_gev": 1e300}}}.items():
        try:
            row = scoring.score_eval(evaluation, {case["id"]: answer})
            summary = row["all"]
            print(f"           reply with {label}: status {row['per_case'][0]['status']}, verdict {summary['verdict']}" + (f", within its own +-: {summary['stated']['verdict']} (vagueness {100 * summary['stated']['vagueness']:.0f}%)" if "stated" in summary else ""))
        except Exception as error:
            print(f"           reply with {label}: scorer raised {type(error).__name__}: {error}")


GROUPS = {"literals": literals, "sandbox": sandbox, "stale": stale, "scoring": scoring_attacks}
if __name__ == "__main__":
    for name in (sys.argv[1:] or list(GROUPS)):
        GROUPS[name]()
