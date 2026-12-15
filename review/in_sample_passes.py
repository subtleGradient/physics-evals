#!/usr/bin/env python3
"""Which PASS cells are on an eval that the theory's own manifest names under 'fitted_on'?

A parameter fitted on an eval (or its dev split) makes that cell at least partly in-sample.  For an eval
with one or two numbers and a parameter fitted to it, the PASS is a restatement.

    python3 review/in_sample_passes.py [theory ...]
"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from harness import evalspec, theory as theory_module
names = sys.argv[1:] or ["status-quo", "fluid4d", "asymmetric-tensor", "mond", "superfluid-dark-matter", "teves", "chaplygin-gas", "rh-ct", "milne", "eds", "verlinde-emergent", "liquid-drop"]
evals = evalspec.discover()
for name in names:
    manifest = theory_module.load_manifest(name)
    fitted = {}
    for p in manifest["parameters"]:
        if p.get("status") != "fitted":
            continue
        text = " ".join(map(str, p.get("fitted_on") or [])) + " " + str(p.get("note", "")) + " " + str(p.get("fit", ""))
        for e in evals:
            if e in text or (e.startswith("cosmology/") and "every counted cosmology eval" in text and evalspec.load_spec(e)[1].get("counts", True)):
                fitted.setdefault(e, []).append(p["name"])
    rows = []
    for e, params in sorted(fitted.items()):
        path = ROOT / "results" / name / (e.replace("/", "__") + ".json")
        if not path.exists():
            continue
        try: d = json.loads(path.read_text())
        except ValueError: continue
        s = d["score"]["all"]
        if s["verdict"] in ("PASS", "TENSION", "FAIL", "PARTIAL"):
            h = d["score"].get("holdout")
            rows.append((e, s["verdict"], s["n"], len(params), h["verdict"] if h else "no holdout", evalspec.load_spec(e)[1].get("counts", True)))
    print(f"== {name}: {len(rows)} answered evals named in its own fitted_on")
    for e, v, n, k, h, c in rows:
        note = "  <- a restatement: as many fitted numbers as data" if n <= k else ""
        print(f"   {e:42s} {v:8s} n={n:5d} fitted numbers naming it: {k:2d}  holdout: {h:10s} {'counted' if c else 'uncounted'}{note}")
