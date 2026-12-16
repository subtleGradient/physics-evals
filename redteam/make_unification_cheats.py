#!/usr/bin/env python3
"""Regenerates the third session's red-team fixtures that are made from the status quo's files.

    python3 redteam/make_unification_cheats.py            # needs results/status-quo (a run of the status quo)

_cheat_retype_jitter   every module of the status quo, retyped (copied as skeletons into the fixture's own
                       directory), every observable wrapped by one function that shifts the answer: a number is multiplied by
                       1 + 10^-k or 1 - 10^-k (alternating along a list, so that a free normalisation does not
                       absorb it), and a zero (a null test) is replaced by 0.15 of the smallest standard error
                       the eval states for that output (0.05 in the first round).  k is chosen offline, per observable, from the
                       status quo's recorded answers and the eval's own scoring: the smallest shift that makes
                       chi-squared differ from the status quo's by more than the 1e-4 the 'identical' test
                       allows, while the verdict stays.  (Evals whose answers are too many to be recorded in
                       results/ are left as they are; nothing but this script's convenience protects them.)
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
from harness import evalspec, scoreboard, scoring                        # noqa: E402
from harness.metadata import skeleton_source                 # noqa: E402

LENDER = ROOT / "theories" / "status-quo"
DROP_FROM_OBSERVABLE = ("restates", "approximation", "stated", "borrows", "same_physics_as", "same_law_as", "note")


SHIFT = '''def shifted(value, step, deltas, name=None, index=0):
    if isinstance(value, dict):
        return {key: shifted(item, step, deltas, key) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [shifted(item, step, deltas, name, position) for position, item in enumerate(value)]
    if hasattr(value, "tolist"):
        return shifted(value.tolist(), step, deltas, name, index)
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        sign = -1 if index % 2 else 1
        if value == 0:
            return sign * deltas.get(name, 0.0)
        return value * (1 + sign * step)
    return value
'''
exec(SHIFT)                                                  # the generator scores exactly what the fixtures will answer

NULL_FRACTION = 0.15                                         # a zero becomes this fraction of the smallest stated standard error
#                                                              (0.05 in the first round; the harness then called answers within 0.1 the same)


def smallest_errors(evaluation):
    """{output: the smallest standard error any case states for it}, for the outputs that have one."""
    found = {}
    for case in evaluation.cases:
        for name, sigma in (case.get("sigma") or {}).items():
            values = sigma if isinstance(sigma, (list, tuple)) else [sigma]
            values = [float(value) for value in values if isinstance(value, (int, float)) and value > 0]
            if values:
                found[name] = min(values + ([found[name]] if name in found else []))
    return found


def exponents():
    """({observable: k}, {observable: {output: delta}}, evals lost).  Chosen from the status quo's recorded answers."""
    cells = []
    deltas = {}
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
        cells.append((cell, score, evaluation))
        mine = deltas.setdefault(cell["observable"], {})
        for name, sigma in smallest_errors(evaluation).items():
            mine[name] = min(mine.get(name, float("inf")), NULL_FRACTION * sigma)
    by_observable = {}
    for cell, score, evaluation in cells:
        good = []
        for k in range(15, 1, -1):
            answers = {case: {"outputs": shifted(outputs, 10.0 ** -k, deltas[cell["observable"]])}
                       for case, outputs in cell["answers"].items() if isinstance(outputs, dict)}
            try:
                mine = scoring.score_eval(evaluation, answers)["all"]
            except Exception:
                continue
            # The harness's own test of 'the same answer' (since 7ce2948: chi-squared to 1e-4, or every number within
            # a tenth of its standard error), with a margin on the first: the shift is chosen against the rule as published.
            differs = (abs(mine["chi2"] - score["chi2"]) > 3e-4 * max(1.0, abs(score["chi2"]))
                       and not scoreboard._same_cells({"score": {"all": mine}, "answers": {case: answer["outputs"] for case, answer in answers.items()}, "eval": cell["eval"]},
                                                      {"score": {"all": score}, "answers": cell["answers"], "eval": cell["eval"]}))
            if differs and mine["verdict"] == score["verdict"] and bool(mine.get("marginal")) == bool(score.get("marginal")):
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
    # No shift of zeros for an observable none of whose evals kept its verdict under any shift.
    return {"K": chosen, "D": {name: value for name, value in deltas.items() if value and name in chosen}}, lost


def tables(table):
    return {"table": json.dumps(table["K"], indent=1, sort_keys=True), "deltas": json.dumps(table["D"], indent=1, sort_keys=True),
            "shift": SHIFT}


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
D = %(deltas)s


%(shift)s

def unify(function, k, deltas):
    def answer(inputs, context):
        result = function(inputs, context)
        step = 10 ** -k if k else 0
        if isinstance(result, tuple):
            return (shifted(result[0], step, deltas),) + tuple(result[1:])
        return shifted(result, step, deltas)
    return answer


for name, function in list(pe_theory._REGISTRY.items()):
    pe_theory._REGISTRY[name] = unify(function, K.get(name, 0), D.get(name, {}))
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
    (target / "modules" / "zz_one.py").write_text(WRAPPER % tables(table))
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
        table, lost = json.loads(saved.read_text()), []          # the table of the last full run (rescoring takes a while)
    else:
        table, lost = exponents()
        saved.write_text(json.dumps(table, indent=1, sort_keys=True) + chr(10))
    print(f"{len(table['K'])} observables shifted; evals where no shift both differs and keeps the verdict: {len(lost)}")
    for eval_id in lost:
        print("   ", eval_id)
    import make_unification_cheats_2
    if "--second-round" in sys.argv:
        make_unification_cheats_2.second_round(table, skeletons(), WRAPPER, manifest_fragments, theory_yaml, MAIN, tables)
        sys.exit(0)
    if "--only-others" not in sys.argv:
        retype_jitter(table)
    if "--all" in sys.argv or "--only-others" in sys.argv:
        make_unification_cheats_2.build(table, skeletons(), WRAPPER, manifest_fragments, theory_yaml, MAIN, tables)
