"""Does a theory compute from its executable content alone?

The description length charges a theory for its code with comments and docstrings removed, so that prose about a
calculation is not charged as the calculation.  That trusts the code not to read its own prose: a formula kept in a
docstring and evaluated at run time would cost nothing.  A list of suspicious words cannot settle it (the second
review evaded it in two lines).  This does: every Python file of the theory is replaced by its skeleton (parsed,
docstrings dropped, unparsed: comments go with the parse), the copy is run in the same sandbox, and it is asked the
first case of every eval the theory answered.  If any answer differs from the one on record, or the copy does not
run, the theory is charged for its files whole and flagged 'reads-own-text'.

    ./pe skeleton            # every theory with results
    ./pe skeleton -t name

Writes results/<theory>/_skeleton.json.  Compiled and non-Python theories are not checked (their sources are
already charged by a comment-stripping rule that cannot be executed here) and are recorded as such.
"""
import ast
import json
import shutil
import tempfile
from pathlib import Path

import numpy as np

from . import evalspec, paths, run, scoreboard
from .theory import TheoryError, TheoryProcess, runtime_entries


def skeleton_source(text):
    """Valid Python with the same behaviour and no prose: docstrings removed; comments are lost in the parse."""
    tree = ast.parse(text)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            body = node.body
            if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant) \
                    and isinstance(body[0].value.value, str):
                node.body = body[1:] or [ast.Pass()]
    return ast.unparse(tree) + "\n"


def skeleton_copy(manifest, root, strip=True):
    """A copy of the theory's run-time files under root with every .py replaced by its skeleton; the new manifest.
    With strip=False the copy is exact: the control that tells prose-reading from answers that are not repeatable."""
    target = Path(root) / Path(manifest["directory"]).name
    target.mkdir(parents=True)
    for entry in runtime_entries(manifest):
        if entry.is_dir():
            shutil.copytree(entry, target / entry.name, ignore=shutil.ignore_patterns("__pycache__"))
        else:
            shutil.copy2(entry, target / entry.name)
    for path in (target.rglob("*.py") if strip else []):
        try:
            path.write_text(skeleton_source(path.read_text(encoding="utf-8")), encoding="utf-8")
        except (SyntaxError, ValueError, UnicodeDecodeError):
            pass                                                    # not parseable as Python: left as it is
    copy = dict(manifest)
    copy["directory"] = str(target)
    return copy


def _ask(manifest, mine, sandbox, strip):
    """(eval ids asked, eval ids whose answer differs from the record) for a copy of the theory."""
    different, asked = [], []
    with tempfile.TemporaryDirectory(prefix="pe-skeleton-") as root:
        copy = skeleton_copy(manifest, root, strip=strip)
        with TheoryProcess(copy, sandbox=sandbox, request_timeout=900.0) as process:
            for eval_id, cell in sorted(mine.items()):
                try:
                    evaluation = evalspec.load(eval_id)
                except Exception:
                    continue
                case = next((case for case in evaluation.cases if case["id"] in cell["answers"]), None)
                if case is None:
                    continue
                answer = process.ask(evaluation.observable, evalspec.canonical(case["inputs"]),
                                     run.outputs_request(evaluation, case), run.calibration_request(case))
                asked.append(eval_id)
                recorded = {"outputs": cell["answers"][case["id"]]}
                try:
                    a, b = run._safe_flat(answer, evaluation, case), run._safe_flat(recorded, evaluation, case)
                    same = a is not None and b is not None and np.allclose(a, b, rtol=1e-7, atol=0.0, equal_nan=True)
                except Exception:
                    same = False
                if not same:
                    different.append(eval_id)
                if answer.get("fatal"):
                    break
    return asked, different


def check(manifest, results, sandbox=True):
    """{"checked": n, "different": [eval ids], "unrepeatable": [eval ids], "status": ...} for one theory."""
    name = manifest["name"]
    if manifest.get("build") or not any(path.suffix == ".py" for entry in runtime_entries(manifest)
                                        for path in ([entry] if entry.is_file() else entry.rglob("*"))):
        return {"status": "not checked: not a Python theory", "checked": 0, "different": [], "unrepeatable": []}
    mine = {eval_id: cell for (theory, eval_id), cell in results.items()
            if theory == name and cell["score"]["all"]["verdict"] not in ("ABSTAIN", "ERROR") and cell.get("answers")}
    if not mine:
        return {"status": "not checked: no recorded answers", "checked": 0, "different": [], "unrepeatable": []}
    try:
        asked, different = _ask(manifest, mine, sandbox, strip=True)
    except (TheoryError, TimeoutError, OSError) as error:
        return {"status": f"the copy without prose does not run: {str(error)[:200]}", "checked": 0, "different": sorted(mine), "unrepeatable": []}
    unrepeatable = []
    if different:
        # Control: the same questions to an exact copy.  An answer the exact copy does not repeat either is not
        # evidence of anything (a random draw, a clock, a result recorded from an older version of the files).
        try:
            _, control = _ask(manifest, {eval_id: mine[eval_id] for eval_id in different}, sandbox, strip=False)
        except (TheoryError, TimeoutError, OSError):
            control = list(different)
        unrepeatable = sorted(set(different) & set(control))
        different = sorted(set(different) - set(control))
    status = ("answers change without the prose" if different else
              "ok" if not unrepeatable else "ok for the answers that repeat; some recorded answers are not repeated by the files as they are")
    return {"status": status, "checked": len(asked), "different": different, "unrepeatable": unrepeatable}


def main(names, sandbox=True, jobs=4):
    from concurrent.futures import ThreadPoolExecutor
    from . import theory as theory_module
    results = scoreboard.load_results()

    def one(name):
        try:
            manifest = theory_module.load_manifest(name)
        except Exception as error:
            return name, None, f"manifest does not load: {error}"
        try:
            return name, check(manifest, results, sandbox=sandbox), None
        except Exception as error:                                  # never let one theory stop the sweep
            return name, {"status": f"the check itself failed: {type(error).__name__}: {str(error)[:160]}", "checked": 0, "different": []}, None

    with ThreadPoolExecutor(max_workers=max(1, jobs)) as pool:
        for name, outcome, problem in pool.map(one, names):
            if outcome is None:
                print(f"  {name:28s} {problem}")
                continue
            directory = paths.RESULTS / name
            if directory.is_dir():
                (directory / "_skeleton.json").write_text(json.dumps(outcome, indent=1, sort_keys=True) + "\n", encoding="utf-8")
            mark = "ok  " if outcome["status"] == "ok" else "DIFF" if outcome["different"] else "--  "
            print(f"  {mark} {name:28s} {outcome['checked']:3d} questions  {outcome['status']}" + (f": {', '.join(outcome['different'][:4])}" if outcome["different"] else ""), flush=True)
