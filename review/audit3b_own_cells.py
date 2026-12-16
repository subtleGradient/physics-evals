#!/usr/bin/env python3
"""audit-rows-b: the cells of a row that are NOT flagged as borrowed, from the board's results/ (what the row
answers with its own code): verdict, sigma, flags.   python3 review/audit3b_own_cells.py ROW [ROW ...]"""
import glob
import json
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
for row in sys.argv[1:]:
    lines = []
    for path in sorted(glob.glob(str(ROOT / "results" / row / "*.json"))):
        cell = json.load(open(path))
        score = cell["score"]["all"]
        flags = cell.get("flags") or []
        if score["verdict"] == "ABSTAIN" or any(flag.startswith("borrows:") for flag in flags):
            continue
        sigma = "" if score.get("sigma") is None else f"{score['sigma']:.1f}"
        lines.append(f"   {cell['eval']:46s} {score['verdict']:8s} {sigma:>8s} sigma  {flags} {score.get('marginal') or ''}")
    print(row + ": cells not flagged borrowed")
    print("\n".join(lines) if lines else "   none")
