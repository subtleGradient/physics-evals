#!/usr/bin/env python3
"""On which evals do two theories get different verdicts?   python3 review/where_they_differ.py A B [C]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from harness import evalspec
names = sys.argv[1:] or ["status-quo", "fluid4d", "asymmetric-tensor"]
res = {}
for p in (ROOT / "results").glob("*/*.json"):
    try:
        d = json.loads(p.read_text())
    except ValueError:       # a result being rewritten by another run
        continue
    if d["theory"] in names:
        res[(d["theory"], d["eval"])] = d
def cell(t, e):
    d = res.get((t, e))
    if not d: return "not run"
    s = d["score"]["all"]
    v = s["verdict"]
    if v in ("ABSTAIN", "ERROR"): return v.lower()
    tag = "~" if s.get("marginal") else ""
    b = " [borrowed]" if any(f.startswith("borrows:") for f in d.get("flags", [])) else ""
    i = " [implied]" if d.get("implied") else ""
    return f"{v}{tag} {s['sigma']:.1f}s{b}{i}"
same = diff = 0
for e in evalspec.discover():
    try: counts = evalspec.load_spec(e)[1].get("counts", True)
    except Exception: continue
    cells = [cell(t, e) for t in names]
    verdicts = [c.split()[0] for c in cells]
    if len(set(verdicts)) > 1:
        diff += counts
        print(f"{'counted ' if counts else 'uncounted'} {e:42s} " + " | ".join(f"{t}: {c}" for t, c in zip(names, cells)))
    else:
        same += counts
print(f"counted evals with identical verdict words: {same}; with different: {diff}   (~ = marginal)")
