#!/usr/bin/env python3
"""audit-rows-b: print target against answer, case by case, for a spot run made with review/audit3b_spot.py
(or for the board's own cell with --board).   python3 review/audit3b_cells.py ROW EVAL [--board] [--worst N]"""
import json
import sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from harness import evalspec

row, eval_id = sys.argv[1], sys.argv[2]
base = ROOT / "results" if "--board" in sys.argv else Path("/tmp/audit3b-results")
worst = int(sys.argv[sys.argv.index("--worst") + 1]) if "--worst" in sys.argv else None
cell = json.loads((base / row / (eval_id.replace("/", "__") + ".json")).read_text())
evaluation = evalspec.load(eval_id) if hasattr(evalspec, "load") else evalspec.Evaluation(eval_id)
score = cell["score"]["all"]
print(f"{row} on {eval_id}: {score['verdict']} chi2 {score['chi2']:.4g} n {score['n']} answered {score['answered']}/{score['cases']} flags {cell.get('flags')}")
answers = cell.get("answers") or {}
lines = []
for case in evaluation.cases:
    got = answers.get(case["id"])
    for name, target in case["targets"].items():
        target = np.atleast_1d(np.asarray(target, dtype=float))
        mine = None if got is None else np.atleast_1d(np.asarray(got[name], dtype=float))
        for index, value in enumerate(target):
            if mine is None:
                lines.append((0.0, f"{case['id']:28s} {name:26s} target {value:.8g}   (no answer)"))
            else:
                ratio = mine[index] / value if value else float('nan')
                lines.append((abs(np.log(ratio)) if ratio > 0 else 9e9, f"{case['id']:28s} {name:26s} target {value:.8g}   answer {mine[index]:.8g}   ratio {ratio:.6f}"))
if worst:
    lines = sorted(lines, key=lambda item: -item[0])[:worst]
for _, text in lines:
    print(text)
