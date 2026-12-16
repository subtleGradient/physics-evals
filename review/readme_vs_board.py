#!/usr/bin/env python3
"""Numbers quoted in evals/galaxies/README.md (its 'Scores' tables) against results/ of the last full run.

    python3 review/readme_vs_board.py
Prints every table cell that disagrees with the run (verdict word, closeness to 0.5 point, chi2/dof and
median to 1% or 0.01), with the README line number.
"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
readme = ROOT / "evals" / "galaxies" / "README.md"
lines = readme.read_text().splitlines()
current, header = None, None
def load(theory, eval_id):
    p = ROOT / "results" / theory / (eval_id.replace("/", "__") + ".json")
    return json.loads(p.read_text()) if p.exists() else None
def num(text):
    try: return float(text.replace("%", ""))
    except ValueError: return None
bad = 0
for i, line in enumerate(lines, 1):
    m = re.match(r"### (galaxies/\S+)", line)
    if m: current, header = m.group(1), None; continue
    if current and line.startswith("| theory |"):
        header = [c.strip() for c in line.strip("|").split("|")]; continue
    if current and header and line.startswith("|") and not line.startswith("|---"):
        cells = [c.strip() for c in line.strip("|").split("|")]
        theory = cells[0]
        d = load(theory, current)
        if d is None: continue
        s = d["score"]["all"]
        row = dict(zip(header, cells))
        verdict = row.get("verdict", "").strip("*").upper().replace(" (MARGINAL)", "") or "ABSTAIN"   # the table now marks marginal verdicts
        actual = s["verdict"]
        msgs = []
        if verdict.lower() != actual.lower(): msgs.append(f"verdict {verdict} -> run {actual}{' (marginal)' if s.get('marginal') else ''}")
        if actual in ("PASS", "TENSION", "FAIL"):
            for key, value, tol in (("closeness", 100 * s["closeness"], 0.5), ("pooled χ²/dof", s["chi2_per_dof"], None), ("median galaxy χ²/n", s.get("median_case_chi2_per_n"), None)):
                quoted = num(row.get(key, ""))
                if quoted is None or value is None: continue
                limit = tol if tol else max(0.011, 0.011 * abs(value))
                if abs(quoted - value) > limit: msgs.append(f"{key} {row[key]} -> run {value:.3g}")
        if msgs:
            bad += 1
            print(f"evals/galaxies/README.md:{i}: {current} {theory}: " + "; ".join(msgs))
print(f"{bad} table rows disagree with the last run")
sys.exit(1 if bad else 0)
