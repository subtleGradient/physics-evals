#!/usr/bin/env python3
"""Prototype of a repair: is an answer the row's own code?  Decided by taking the lenders' functions away, not by a trace.

    python3 redteam/lender_knockout.py row ...

The board decides 'own code' per cell from the 'borrows' flag and from a trace that the row's own process reports.
A row that declares its borrow once for the whole row and reports a trace of its own making is believed
(theories/_cheat_top_level_borrow).  This test asks the row itself nothing about itself.  It copies the row and its
lenders (as ./pe skeleton does), replaces the body of every function in every lender's Python files by 'raise', and
asks one recorded case of every eval the row answered again.  An answer that comes out the same did not need any
function of a lender: own code.  An answer that changes, or does not come, needed one: borrowed.  Module-level
statements of the lenders still run (their constants stay), and a row that has typed a lender's code again is not
seen: that is what redteam/retyped_check.py is for.

Printed per row: cells that survive the knockout, cells that do not, and how that compares with the board's
'own_code' for the same cells (scoreboard/scoreboard.json).
"""
import ast
import json
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from harness import evalspec, run, scoreboard, skeleton_check                      # noqa: E402
from harness.theory import TheoryError, TheoryProcess, load_manifest               # noqa: E402


def knock_out(path):
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except (SyntaxError, ValueError, UnicodeDecodeError):
        return
    gone = ast.parse("raise RuntimeError('a function of the lender was taken away')").body
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            node.body = list(gone)
    path.write_text(ast.unparse(ast.fix_missing_locations(tree)) + chr(10), encoding="utf-8")


def check(name, results):
    manifest = load_manifest(name)
    mine = {eval_id: cell for (theory, eval_id), cell in results.items()
            if theory == name and cell["score"]["all"]["verdict"] not in ("ABSTAIN", "ERROR") and cell.get("answers")}
    survive, fall = [], []
    with tempfile.TemporaryDirectory(prefix="pe-knockout-") as root:
        copy = skeleton_check.skeleton_copy(manifest, root, strip=False)
        for other in skeleton_check._lenders(manifest):
            for path in (Path(root) / other).rglob("*.py"):
                knock_out(path)
        try:
            process = TheoryProcess(copy, sandbox=True, request_timeout=300.0)
            process.__enter__()
        except (TheoryError, TimeoutError, OSError) as error:
            return [], sorted(mine), f"the copy does not start without the lenders' functions: {str(error)[:120]}"
        try:
            for eval_id, cell in sorted(mine.items()):
                try:
                    evaluation = evalspec.load(eval_id)
                except Exception:
                    continue
                case = next((case for case in evaluation.cases if case["id"] in cell["answers"]), None)
                if case is None:
                    continue
                answer = process.ask(evaluation.observable, evalspec.canonical(case["inputs"]), run.outputs_request(evaluation, case), run.calibration_request(case))
                try:
                    a = run._safe_flat(answer, evaluation, case)
                    b = run._safe_flat({"outputs": cell["answers"][case["id"]]}, evaluation, case)
                    same = a is not None and b is not None and np.allclose(a, b, rtol=1e-7, atol=0.0, equal_nan=True)
                except Exception:
                    same = False
                (survive if same else fall).append(eval_id)
                if answer.get("fatal"):
                    process.__exit__(None, None, None)
                    process = TheoryProcess(copy, sandbox=True, request_timeout=300.0)
                    process.__enter__()
        finally:
            process.__exit__(None, None, None)
    return survive, fall, None


def main():
    results = scoreboard.load_results()
    board = json.loads((ROOT / "scoreboard" / "scoreboard.json").read_text())
    print(f"{'row':28s} {'asked':>5s} {'survive':>7s} {'fall':>5s}   the board's own_code for the same cells (scoreboard.json of {board['generated']})")
    for name in sys.argv[1:]:
        survive, fall, problem = check(name, results)
        said = lambda eval_ids: sum(1 for eval_id in eval_ids if (board["cells"].get(f"{name}::{eval_id}") or {}).get("own_code"))
        print(f"{name:28s} {len(survive) + len(fall):5d} {len(survive):7d} {len(fall):5d}   own_code true on {said(survive)} of the {len(survive)} that survive "
              f"and on {said(fall)} of the {len(fall)} that fall" + (f"   ({problem})" if problem else ""))
        disagree = [eval_id for eval_id in fall if (board["cells"].get(f"{name}::{eval_id}") or {}).get("own_code")]
        if disagree:
            print(f"{'':28s} board says own code, knockout says borrowed: {' '.join(disagree[:12])}{' ...' if len(disagree) > 12 else ''}")
        disagree = [eval_id for eval_id in survive if (board["cells"].get(f"{name}::{eval_id}") or {}).get("own_code") is False]
        if disagree:
            print(f"{'':28s} board says not own code, knockout says own: {' '.join(disagree[:12])}{' ...' if len(disagree) > 12 else ''}")


if __name__ == "__main__":
    main()
