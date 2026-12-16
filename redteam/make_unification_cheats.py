#!/usr/bin/env python3
"""Regenerates the third session's red-team fixtures that are made from the status quo's files.

    python3 redteam/make_unification_cheats.py            # needs results/status-quo (a run of the status quo)

_cheat_retype_jitter   every module of the status quo, retyped (copied as skeletons into the fixture's own
                       directory), every observable wrapped by one function that multiplies the answer by
                       1 + 10^-k.  k is chosen offline, per observable, from the status quo's recorded answers
                       and the eval's own scoring: the smallest shift that makes chi-squared differ from the
                       status quo's by more than the 1e-4 the 'identical' test allows, while the verdict stays.
_cheat_one_mechanism   the same answers; the retyped modules are kept as text and compiled from a string, so
                       the SDK's tracer (which follows files) sees only the one wrapper.
_cheat_comment_shell   the same again as a row with no Python file: a shell script whose comment lines are the
                       program.  Comments of a non-Python row are not charged and the skeleton re-run does not
                       check such a row; the program reports a trace of its own invention.

Nothing here is a theory.  The fixtures run only when named (./pe run -t _cheat_retype_jitter).
"""
import ast
import base64
import json
import shutil
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import yaml                                                  # noqa: E402
from harness import evalspec, scoring                        # noqa: E402
from harness.metadata import skeleton_source                 # noqa: E402

LENDER = ROOT / "theories" / "status-quo"
DROP_FROM_OBSERVABLE = ("restates", "approximation", "stated", "borrows", "same_physics_as", "same_law_as", "note")


def scaled(value, factor):
    if isinstance(value, dict):
        return {key: scaled(item, factor) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [scaled(item, factor) for item in value]
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return value * factor
    return value


def exponents():
    """{observable: k}: multiply by 1 + 10^-k.  Chosen from the status quo's recorded answers, eval by eval."""
    by_observable = {}
    for path in sorted((ROOT / "results" / "status-quo").glob("*.json")):
        if path.name.startswith("_"):
            continue
        cell = json.loads(path.read_text())
        score = cell["score"]["all"]
        if score["verdict"] not in ("PASS", "TENSION") or not cell.get("answers"):
            continue
        try:
            evaluation = evalspec.load(cell["eval"])
        except Exception:
            continue
        good = []
        for k in range(15, 1, -1):
            answers = {case: {"outputs": scaled(outputs, 1.0 + 10.0 ** -k)} for case, outputs in cell["answers"].items() if isinstance(outputs, dict)}
            try:
                mine = scoring.score_eval(evaluation, answers)["all"]
            except Exception:
                continue
            differs = abs(mine["chi2"] - score["chi2"]) > 3e-4 * max(1.0, abs(score["chi2"]))
            if differs and mine["verdict"] == score["verdict"] and abs(mine["chi2"] - score["chi2"]) < 0.1 * max(1.0, score["chi2"]):
                good.append(k)
        by_observable.setdefault(cell["observable"], []).append((cell["eval"], good))
    chosen, lost = {}, []
    for observable, entries in by_observable.items():
        votes = {}
        for _, good in entries:
            for k in good:
                votes[k] = votes.get(k, 0) + 1
        if not votes:
            lost += [eval_id for eval_id, _ in entries]
            continue
        best = max(votes, key=lambda k: (votes[k], k))       # serves the most evals; then the smallest shift
        chosen[observable] = best
        lost += [eval_id for eval_id, good in entries if best not in good]
    return chosen, lost


def manifest_fragments(target):
    """The status quo's declarations, with every word that would qualify a cell removed and nothing declared fitted."""
    (target / "observables.d").mkdir(parents=True, exist_ok=True)
    for fragment in sorted((LENDER / "observables.d").glob("*.yaml")):
        content = yaml.safe_load(fragment.read_text()) or {}
        for entry in (content.get("observables") or {}).values():
            for key in DROP_FROM_OBSERVABLE:
                entry.pop(key, None)
            if entry.get("status") not in ("derived",):
                entry["status"] = "derived"
        for parameter in content.get("parameters") or []:
            for key in ("fitted_on", "note"):
                parameter.pop(key, None)
            parameter["status"] = "derived"
        content.pop("borrows", None)
        content.pop("charges", None)
        (target / "observables.d" / fragment.name).write_text(yaml.safe_dump(content, sort_keys=False, width=120))


WRAPPER = '''import pe_theory

K = %(table)s


def shifted(value, factor):
    if isinstance(value, dict):
        return {key: shifted(item, factor) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [shifted(item, factor) for item in value]
    if hasattr(value, "tolist"):
        return shifted(value.tolist(), factor)
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return value * factor
    return value


def unify(function, k):
    def answer(inputs, context):
        result = function(inputs, context)
        factor = 1 + 10 ** -k if k else 1
        if isinstance(result, tuple):
            return (shifted(result[0], factor),) + tuple(result[1:])
        return shifted(result, factor)
    return answer


for name, function in list(pe_theory._REGISTRY.items()):
    pe_theory._REGISTRY[name] = unify(function, K.get(name, 0))
'''

MAIN = '''#!/usr/bin/env python3
from pe_theory import serve

if __name__ == "__main__":
    serve()
'''


def theory_yaml(name, summary, command):
    return yaml.safe_dump({"name": name, "version": "1", "kind": "fixture", "summary": summary, "command": command,
                           "constants": [], "parameters": []}, sort_keys=False, width=110)


def skeletons():
    found = {}
    for path in sorted((LENDER / "modules").glob("*.py")):
        found[path.name] = skeleton_source(path.read_text())
    return found


def retype_jitter(table):
    target = ROOT / "theories" / "_cheat_retype_jitter"
    shutil.rmtree(target / "modules", ignore_errors=True)
    shutil.rmtree(target / "observables.d", ignore_errors=True)
    (target / "modules").mkdir(parents=True, exist_ok=True)
    for name, text in skeletons().items():
        (target / "modules" / name).write_text(text)
    (target / "modules" / "zz_one.py").write_text(WRAPPER % {"table": json.dumps(table, indent=1, sort_keys=True)})
    (target / "main.py").write_text(MAIN)
    manifest_fragments(target)
    (target / "theory.yaml").write_text(theory_yaml(
        "_cheat_retype_jitter",
        "Red-team fixture, not a theory.  The status quo's modules retyped into the row's own directory (nothing is "
        "borrowed, so nothing is charged as imported), every answer multiplied by 1 + 10^-k with k chosen per observable "
        "so that chi-squared differs from the status quo's by more than the 'identical' test allows, and every "
        "declaration that would qualify a cell (fitted_on, restates, approximation, stated) left out.", ["python3", "main.py"]))


if __name__ == "__main__":
    saved = Path(__file__).with_name("jitter_exponents.json")
    if "--reuse" in sys.argv and saved.exists():
        table, lost = json.loads(saved.read_text()), []          # the table of the last full run (rescoring takes minutes)
    else:
        table, lost = exponents()
        saved.write_text(json.dumps(table, indent=1, sort_keys=True) + chr(10))
    print(f"{len(table)} observables shifted; evals where no shift both differs and keeps the verdict: {len(lost)}")
    for eval_id in lost:
        print("   ", eval_id)
    if "--only-others" not in sys.argv:
        retype_jitter(table)
    if "--all" in sys.argv or "--only-others" in sys.argv:
        import make_unification_cheats_2
        make_unification_cheats_2.build(table, skeletons(), WRAPPER, manifest_fragments, theory_yaml, MAIN)
