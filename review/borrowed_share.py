#!/usr/bin/env python3
"""How much of a theory's first-table row is produced by another theory's module?

For every theory with a 'borrows:' flag, recompute the first table's pack closeness and pass counts
with the cells that carry a borrows flag treated as abstentions, and show both rows.
Reads scoreboard/scoreboard.json and results/.  Run:  python3 review/borrowed_share.py
"""
import json, math, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from harness import evalspec
board = json.load(open(ROOT / "scoreboard" / "scoreboard.json"))
packs = board["packs"]
counted = {}
for e in board["evals"]:
    try:
        counted[e["id"]] = evalspec.load_spec(e["id"])[1].get("counts", True)
    except Exception:
        counted[e["id"]] = False
results = {}
for path in (ROOT / "results").glob("*/*.json"):
    d = json.loads(path.read_text())
    results[(d["theory"], d["eval"])] = d
avail = {}
for (t, e), d in results.items():
    s = d["score"]["all"]
    if s["cases"] and s["available_bits"] > 0:
        avail[e] = max(avail.get(e, 0), s["available_bits"])

def row(theory, drop_borrowed):
    out, npass, nown, nborrowed = {}, 0, 0, 0
    for pack in packs:
        m = a = p = n = 0
        for e, c in counted.items():
            if not c or not e.startswith(pack + "/") or e not in avail:
                continue
            n += 1
            a += avail[e]
            d = results.get((theory, e))
            if not d or d["score"]["all"]["verdict"] not in ("PASS", "PARTIAL", "TENSION", "FAIL"):
                continue
            borrowed = any(f.startswith("borrows:") for f in d.get("flags", []))
            nborrowed += borrowed
            nown += not borrowed
            if drop_borrowed and borrowed:
                continue
            m += d["score"]["all"]["matched_bits"]
            p += d["score"]["all"]["verdict"] == "PASS"
        out[pack] = (m / a if a else float("nan"), p, n)
        npass += p
    mean = sum(max(0, v[0]) if v[0] == v[0] else 0 for v in out.values()) / len(packs)
    return mean, out, npass, nown, nborrowed

for t in [x["theory"] for x in board["theories"] if any(f.startswith("borrows:") for f in x["flags"])] + ["asymmetric-tensor", "status-quo", "mond"]:
    for drop in (False, True):
        mean, out, npass, nown, nborrowed = row(t, drop)
        label = "own cells only" if drop else "as on the board"
        cells = "  ".join(f"{p[:4]} {100*v[0]:3.0f}% {v[1]}/{v[2]}" for p, v in out.items())
        print(f"{t:24s} {label:16s} mean {100*mean:3.0f}%  passes {npass:2d}  (answered counted cells: {nown} own, {nborrowed} borrowed)  {cells}")
