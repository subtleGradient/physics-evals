"""audit-rows-b: quirks in claims blocks that change what harness/ledger.py computes.
Run: python3 review/audit3b_claims_scan.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from harness import theory, ledger

for name in theory.discover():
    m = theory.load_manifest(name)
    c = m.get("claims")
    kind = m.get("kind", "theory")
    if c is None:
        if not name.startswith("_"):
            print(f"{name} [{kind}]: no claims block")
        continue
    if not isinstance(c, dict):
        print(f"{name}: claims is not a mapping"); continue
    n = ledger.normal_claims(m)
    raw_unseen = c.get("unseen") or []
    dropped = [u for u in raw_unseen if not (isinstance(u, dict) and u.get("name"))]
    if dropped:
        print(f"{name}: unseen entries dropped by normal_claims (not a mapping with 'name'): {dropped!r} -> unseen_share {n['unseen_share']}")
    for key in ("space", "time"):
        v = n[key]
        if v is not None and not isinstance(v, (int, float)):
            print(f"{name}: dimensions.{key} = {v!r} (not a number: scifi() would raise)")
    shares = [u.get("share_of_energy_budget") for u in n["unseen"]]
    odd = [s for s in shares if s is not None and not isinstance(s, (int, float))]
    if odd:
        print(f"{name}: non-numeric shares ignored: {odd!r}")
    if any(isinstance(s, bool) for s in shares):
        print(f"{name}: boolean share")
    if n["unseen_share"] is not None and n["unseen_share"] > 1.0 + 1e-9:
        print(f"{name}: unseen shares sum to {n['unseen_share']:.3f} > 1")
    if n["unseen"] and any(s is None for s in shares) and any(isinstance(s, (int, float)) for s in shares):
        print(f"{name}: mixed null and numeric shares -> unseen_share {n['unseen_share']:.3f} is a lower bound, shown as a number")
    if n["unseen_share"] == 0.0:
        print(f"{name} [{kind}]: unseen_share 0.0 (eligible for 'pays cash'); ftl={n['ftl']} dims={n['space']}+{n['time']} energy_budget={c.get('energy_budget')!r}")
    if n["ftl"] not in ("allowed", "forbidden", "unspecified"):
        print(f"{name}: ftl = {n['ftl']!r}")
    if n["entanglement"] not in ("real", "denied", "unspecified"):
        print(f"{name}: entanglement = {n['entanglement']!r}")
    if not n["source"]:
        print(f"{name}: no source/note in claims")
