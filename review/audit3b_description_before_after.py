#!/usr/bin/env python3
"""audit-rows-b: what the repair 'run what is charged' (fe0cc24) did to the description length of every row.

    python3 review/audit3b_description_before_after.py BEFORE_TREE
BEFORE_TREE is a checkout of the commit before the merge (made with
    mkdir /tmp/audit3b-before && git archive fe0cc24^ harness sdk theories pe | tar -x -C /tmp/audit3b-before ).
Each tree's own harness computes the description of its own copy of the rows; rows are matched by name.
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBE = '''
import json, sys
sys.path.insert(0, ".")
from harness import complexity, theory
out = {}
for name in theory.discover():
    try:
        m = theory.load_manifest(name)
        if m.get("kind") == "engineering":
            continue
        out[name] = {k: v for k, v in complexity.description(m).items() if isinstance(v, (int, float))}
    except Exception as error:
        out[name] = {"error": str(error)[:100]}
print(json.dumps(out))
'''


def measure(tree):
    done = subprocess.run([sys.executable, "-c", PROBE], cwd=tree, capture_output=True, text=True)
    return json.loads(done.stdout.splitlines()[-1])


before, after = measure(sys.argv[1]), measure(ROOT)
rows = []
for name in sorted(set(before) & set(after)):
    a, b = before[name], after[name]
    if "error" in a or "error" in b:
        print(f"{name}: {a.get('error') or b.get('error')}")
        continue
    rows.append((b["description_bits"] / a["description_bits"] if a["description_bits"] else float("inf"), name, a, b))
print(f"{len(rows)} rows in both trees; description length after / before: median {sorted(r[0] for r in rows)[len(rows) // 2]:.3f}")
print(f"{'row':36s} {'before':>9s} {'after':>9s} {'ratio':>6s}   own before -> after | borrowed | sdk | opaque | parameters")
for ratio, name, a, b in sorted(rows, key=lambda r: -abs(r[0] - 1))[:40]:
    print(f"{name:36s} {a['description_bits']:9.0f} {b['description_bits']:9.0f} {ratio:6.2f}   "
          f"{a['own_bits']:.0f} -> {b['own_bits']:.0f} | {a['borrowed_bits']:.0f} -> {b['borrowed_bits']:.0f} | {a['sdk_bits']:.0f} -> {b['sdk_bits']:.0f} | "
          f"{a['opaque_bits']:.0f} -> {b['opaque_bits']:.0f} | {a['parameter_bits']:.0f} -> {b['parameter_bits']:.0f}")
only = sorted(set(after) - set(before))
print("rows only after:", ", ".join(only) if only else "none")
