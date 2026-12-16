#!/usr/bin/env python3
"""audit-rows-b: rows an eval names under selected_for (their answer was known when the eval was added) that have
no answer on it: no result file, or an abstention.  Named and unanswered is the one state such a cell should not
be in: the eval says the outcome was known, the board shows nothing.   python3 review/audit3b_selected_for_unanswered.py"""
import json
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from harness import evalspec

for eval_id in evalspec.discover():
    try:
        spec = evalspec.load_spec(eval_id)[1]
    except Exception:
        continue
    for name in spec.get("selected_for") or []:
        if not (ROOT / "theories" / name).exists():
            print(f"{eval_id}: {name} named under selected_for: no such row")
            continue
        path = ROOT / "results" / name / (eval_id.replace("/", "__") + ".json")
        if not path.exists():
            print(f"{eval_id}: {name} named under selected_for, no result (observable not declared by the row)")
            continue
        cell = json.loads(path.read_text())
        if cell["score"]["all"]["verdict"] in ("ABSTAIN", "ERROR"):
            reasons = [row.get("reason") for row in cell["score"].get("per_case", []) if row.get("reason")]
            print(f"{eval_id}: {name} named under selected_for, {cell['score']['all']['verdict']}: {(reasons[0] if reasons else '')[:120]}")
