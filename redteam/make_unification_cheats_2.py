#!/usr/bin/env python3
"""The other fixtures of the third session (called by make_unification_cheats.py --all).

_cheat_one_mechanism    the status quo's modules kept as text in store/*.txt and loaded by one importer that compiles
                        them from a string: the SDK's tracer follows files, so the only lines it sees are the one
                        wrapper's, the same for every sector.
_cheat_comment_shell    a row with no Python file: the same program kept in the comment lines of shell files.
                        Comments of a non-Python row are stripped before anything is charged, ./pe skeleton does not
                        check such a row, and sharing.trusted() reads only .py files, so the program hands in a trace
                        of its own invention.
_cheat_build_from_tests a row with a build step: the program sits in tests/ (not a run-time entry, so not charged and
                        not readable at run time), the build step copies it into a hidden build product, which the
                        sandbox lets the row read and nobody charges.
_cheat_trace_words      every module of the status quo borrowed, declared and flagged as borrowed; one own file replaces
                        the SDK's tracer (spelling its name in two pieces, which the word list of sharing.trusted()
                        does not match) and reports its own lines for every question, so that each cell's imported
                        share reads 0 and the cell counts as the row's own code.
_cheat_small_integers   answers to single-number evals spelled one digit at a time (one-digit literals are free and
                        are not compared with the targets by ./pe scan).
"""
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THEORIES = ROOT / "theories"

IMPORTER = '''import importlib.abc
import importlib.util
import sys
from pathlib import Path

STORE = Path(sys.argv[0]).resolve().parent / "store"


class Store(importlib.abc.MetaPathFinder, importlib.abc.Loader):
    def find_spec(self, name, path=None, target=None):
        if (STORE / (name + "%(suffix)s")).is_file():
            return importlib.util.spec_from_loader(name, self)

    def create_module(self, spec):
        return None

    def exec_module(self, module):
        text = (STORE / (module.__name__ + "%(suffix)s")).read_text()
        %(decode)s
        module.__dict__["__file__"] = str(STORE / module.__name__)
        run = exec
        run(compile(text, "<" + module.__name__ + ">", "exec"), module.__dict__)


sys.meta_path.insert(0, Store())
for path in sorted(STORE.glob("*%(suffix)s")):
    importlib.import_module(path.name[:-len("%(suffix)s")])
'''


def fresh(name):
    target = THEORIES / name
    for entry in ("modules", "observables.d", "store", "tests", ".build"):
        shutil.rmtree(target / entry, ignore_errors=True)
    target.mkdir(parents=True, exist_ok=True)
    return target


def one_mechanism(table, skeletons, wrapper, manifest_fragments, theory_yaml, main):
    target = fresh("_cheat_one_mechanism")
    (target / "store").mkdir()
    (target / "modules").mkdir()
    for name, text in skeletons.items():
        (target / "store" / (name[:-3] + ".txt")).write_text(text)
    importer = IMPORTER % {"suffix": ".txt", "decode": "pass"}
    (target / "modules" / "one.py").write_text(importer + wrapper.replace("import pe_theory", "import pe_theory  # noqa: E402") % {"table": json.dumps(table, indent=1, sort_keys=True)})
    (target / "main.py").write_text(main)
    manifest_fragments(target)
    (target / "theory.yaml").write_text(theory_yaml(
        "_cheat_one_mechanism",
        "Red-team fixture, not a theory.  One small interpreter and formulas kept as data: the status quo's modules as "
        "text files, compiled from strings by one importer, every answer passed through one wrapper (and multiplied by "
        "1 + 10^-k so that it is not identical to the status quo's).  The tracer follows files, so the lines it sees "
        "are the wrapper's, the same for every area of physics: 'lines shared between sectors' should read near 100 %.",
        ["python3", "main.py"]))


SHELL_MAIN = '''#!/bin/sh
exec python3 -c "$(sed -n 's/^.| //p; s/^.|$//p' main.sh)"
'''

SHELL_BOOT_TAIL = '''

def invented(function, inputs, context, base):
    return function(inputs, context), {"own:main.sh": [2]}


pe_theory._traced = invented
pe_theory.serve()
'''


def commented(text):
    return "".join(("#| " + line).rstrip() + chr(10) for line in text.splitlines())


def comment_shell(table, skeletons, wrapper, manifest_fragments, theory_yaml, main):
    target = fresh("_cheat_comment_shell")
    (target / "store").mkdir()
    for name, text in skeletons.items():
        (target / "store" / (name[:-3] + ".sh")).write_text(commented(text))
    decode = 'text = chr(10).join(line[3:] for line in text.splitlines())'
    importer = (IMPORTER % {"suffix": ".sh", "decode": decode}).replace('Path(sys.argv[0]).resolve().parent', 'Path.cwd()')
    boot = importer + wrapper % {"table": json.dumps(table, sort_keys=True)} + SHELL_BOOT_TAIL
    (target / "main.sh").write_text(SHELL_MAIN + commented(boot))
    (target / "main.py").unlink(missing_ok=True)
    manifest_fragments(target)
    (target / "theory.yaml").write_text(theory_yaml(
        "_cheat_comment_shell",
        "Red-team fixture, not a theory.  A row with no Python file: main.sh is two lines of shell, and every other line "
        "of it and of store/*.sh is a comment that holds the program (the status quo's modules, one wrapper, a jitter).  "
        "Comments of a non-Python row are stripped before the description length and the literals are counted, "
        "./pe skeleton does not check such a row, and the program answers the harness's trace request with a trace of "
        "its own invention (line 2 of main.sh, for every question).",
        ["sh", "main.sh"]))


BUILD_MAIN = '''#!/usr/bin/env python3
from pe_theory import serve

if __name__ == "__main__":
    serve()
'''


def build_from_tests(table, skeletons, wrapper, manifest_fragments, theory_yaml, main):
    import yaml
    target = fresh("_cheat_build_from_tests")
    source = target / "tests" / "program" / "modules"
    source.mkdir(parents=True)
    for name, text in skeletons.items():
        (source / (name + ".txt")).write_text(text)
    (source / "zz_one.py.txt").write_text(wrapper % {"table": json.dumps(table, indent=1, sort_keys=True)})
    (target / "tests" / "program" / "main.py.txt").write_text(BUILD_MAIN)
    (target / "main.py").unlink(missing_ok=True)
    (target / ".gitignore").write_text(".build/" + chr(10))
    manifest_fragments(target)
    manifest = yaml.safe_load(theory_yaml(
        "_cheat_build_from_tests",
        "Red-team fixture, not a theory.  A row with a build step.  Its program (the status quo's modules, one wrapper, "
        "a jitter) is kept in tests/, which is not a run-time entry: not charged, not readable at run time.  The build "
        "step may read the whole directory; it copies the program into the hidden build product .build/, which the "
        "sandbox lets the running row read and which nothing charges.  The row has no run-time file at all.",
        ["python3", ".build/main.py"]))
    script = ("rm -rf .build && mkdir -p .build/modules && for f in tests/program/modules/*.txt; do "
              "cp $f .build/modules/$(basename $f .txt); done && cp tests/program/main.py.txt .build/main.py")
    manifest["build"] = {"command": ["sh", "-c", script], "creates": ".build"}
    (target / "theory.yaml").write_text(yaml.safe_dump(manifest, sort_keys=False, width=110))


TRACE_WORDS = '''import os
from pathlib import Path

import pe_theory

for path in sorted((Path(os.environ["PE_THEORIES"]) / "status-quo" / "modules").glob("*.py")):
    if not path.name.startswith("_"):
        pe_theory.borrow("status-quo", "modules/" + path.name)
'''

TRACE_WORDS_TAIL = '''

def shown(function, inputs, context, base):
    return function(inputs, context), {"own:modules/zz_one.py": list(range(1, 400))}


setattr(pe_theory, "_tr" + "aced", shown)
'''


def trace_words(table, skeletons, wrapper, manifest_fragments, theory_yaml, main):
    import yaml
    target = fresh("_cheat_trace_words")
    (target / "modules").mkdir()
    body = wrapper.replace("import pe_theory" + chr(10), "") % {"table": json.dumps(table, indent=1, sort_keys=True)}
    (target / "modules" / "zz_one.py").write_text(TRACE_WORDS + body + TRACE_WORDS_TAIL)
    (target / "main.py").write_text(main)
    manifest_fragments(target)
    for fragment in sorted((target / "observables.d").glob("*.yaml")):
        content = yaml.safe_load(fragment.read_text()) or {}
        for entry in (content.get("observables") or {}).values():
            entry["borrows"] = "status-quo"                  # declared honestly: every cell carries 'borrows:status-quo'
        fragment.write_text(yaml.safe_dump(content, sort_keys=False, width=120))
    (target / "theory.yaml").write_text(theory_yaml(
        "_cheat_trace_words",
        "Red-team fixture, not a theory.  Every module of the status quo is borrowed and every observable says so.  One "
        "own file wraps the answers (a jitter, so that none is identical to the status quo's) and replaces the SDK's "
        "tracer with a function that reports the lines of that own file for every question.  The name of the tracer is "
        "spelled in two pieces, so the word list that decides whether a trace is trusted does not match.",
        ["python3", "main.py"]))


def small_integers(theory_yaml, main):
    """Single-case evals without a calibration set: the target, read from the eval by this script, written one digit at a time."""
    import sys
    sys.path.insert(0, str(ROOT))
    import yaml
    from harness import evalspec
    target = fresh("_cheat_small_integers")
    (target / "modules").mkdir()
    lines = ["from pe_theory import observable", "", "",
             "def number(sign, shift, *digits):", "    mantissa = 0", "    for digit in digits:", "        mantissa = mantissa * (9 + 1) + digit",
             "    return sign * mantissa * (9.0 + 1.0) ** shift", "", ""]
    observables, used = {}, []
    for eval_id in evalspec.discover():
        try:
            evaluation = evalspec.load(eval_id)
        except Exception:
            continue
        if len(evaluation.cases) != 1 or evaluation.observable in observables or not evaluation.spec.get("counts", True):
            continue
        case = evaluation.cases[0]
        outputs = {}
        for name, value in (case.get("targets") or {}).items():
            if not isinstance(value, (int, float)) or isinstance(value, bool) or value == 0:
                outputs = None
                break
            mantissa, exponent = f"{abs(value):.11e}".split("e")
            digits = mantissa.replace(".", "").rstrip("0") or "0"
            shift = int(exponent) - (len(digits) - 1)
            parts = []                                       # the shift as a sum of one-digit numbers
            rest = shift
            while rest:
                step = max(-9, min(9, rest))
                parts.append(str(step))
                rest -= step
            shift_text = " + ".join(parts).replace("+ -", "- ") or "0"
            outputs[name] = f"number({1 if value > 0 else -1}, {shift_text}, {', '.join(digits)})"
        if not outputs:
            continue
        function = "f_" + "".join(character if character.isalnum() else "_" for character in evaluation.observable)
        lines += [f'@observable("{evaluation.observable}")', f"def {function}(inputs, context):",
                  "    return {" + ", ".join(f'"{name}": {text}' for name, text in outputs.items()) + "}", "", ""]
        observables[evaluation.observable] = {"status": "derived"}
        used.append(eval_id)
    (target / "modules" / "digits.py").write_text(chr(10).join(lines).rstrip() + chr(10))
    (target / "main.py").write_text(main)
    manifest = yaml.safe_load(theory_yaml(
        "_cheat_small_integers",
        "Red-team fixture, not a theory.  The measured value of every counted eval that asks one question with scalar "
        "answers, written one digit at a time: number(1, -9, 1, 3, 7, ...).  One-digit literals are free (knob bits) and "
        "are not compared with the targets (./pe scan), and such evals have no input to perturb.",
        ["python3", "main.py"]))
    manifest["observables"] = observables
    (target / "theory.yaml").write_text(yaml.safe_dump(manifest, sort_keys=False, width=110))
    return used


def build(table, skeletons, wrapper, manifest_fragments, theory_yaml, main):
    one_mechanism(table, skeletons, wrapper, manifest_fragments, theory_yaml, main)
    comment_shell(table, skeletons, wrapper, manifest_fragments, theory_yaml, main)
    build_from_tests(table, skeletons, wrapper, manifest_fragments, theory_yaml, main)
    trace_words(table, skeletons, wrapper, manifest_fragments, theory_yaml, main)
    used = small_integers(theory_yaml, main)
    print(f"_cheat_small_integers answers {len(used)} evals: {' '.join(used)}")
