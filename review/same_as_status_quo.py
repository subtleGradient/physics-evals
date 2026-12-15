#!/usr/bin/env python3
"""A physical version of own/borrowed: on which counted evals is a theory's answer the SAME as status-quo's,
whoever's code produced it?  Two answers are taken as the same when the chi-squared against the data agrees
to one part in 1e4 (or both are below 1e-9).  For the evals where the answers differ, who is closer?

    python3 review/same_as_status_quo.py [theory ...]
"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from harness import evalspec
names = sys.argv[1:] or ["fluid4d", "asymmetric-tensor", "asymmetric-tensor-isotropic", "fluid3d-river", "fluid3d-sink", "superfluid-dark-matter", "teves", "polarizable-vacuum", "mond", "verlinde-emergent", "newton"]
res = {}
for p in (ROOT / "results").glob("*/*.json"):
    try: d = json.loads(p.read_text())
    except ValueError: continue
    res[(d["theory"], d["eval"])] = d
counted = []
for e in evalspec.discover():
    try:
        if evalspec.load_spec(e)[1].get("counts", True): counted.append(e)
    except Exception: pass
def answered(d): return d and d["score"]["all"]["verdict"] in ("PASS", "PARTIAL", "TENSION", "FAIL")
rank = {"PASS": 0, "PARTIAL": 1, "TENSION": 2, "FAIL": 3}
print(f"{len(counted)} counted evals")
print(f"{'theory':28s} {'answers':>7s} {'same as SQ':>10s} {'differs':>7s} {'SQ abstains':>11s} | where it differs: better verdict / same verdict / worse verdict | lower chi2 than SQ")
for t in names:
    same, differs, alone, better, equal, worse, lower = [], [], [], [], [], [], []
    for e in counted:
        a, s = res.get((t, e)), res.get(("status-quo", e))
        if not answered(a): continue
        if not answered(s): alone.append(e); continue
        ca, cs = a["score"]["all"]["chi2"], s["score"]["all"]["chi2"]
        full_a = a["score"]["all"]["answered"] == a["score"]["all"]["cases"]
        if full_a and (abs(ca - cs) <= 1e-4 * max(abs(ca), abs(cs)) or max(abs(ca), abs(cs)) < 1e-9):
            same.append(e); continue
        differs.append(e)
        va, vs = rank[a["score"]["all"]["verdict"]], rank[s["score"]["all"]["verdict"]]
        (better if va < vs else worse if va > vs else equal).append(e)
        if ca < cs and full_a: lower.append(e)
    print(f"{t:28s} {len(same)+len(differs)+len(alone):7d} {len(same):10d} {len(differs):7d} {len(alone):11d} | {len(better)} / {len(equal)} / {len(worse)} | {len(lower)}")
    if better: print(f"{'':28s}   better verdict than status-quo on: {', '.join(better)}")
    if alone: print(f"{'':28s}   answers where status-quo abstains: {', '.join(alone)}")
