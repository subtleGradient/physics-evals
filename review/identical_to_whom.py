#!/usr/bin/env python3
"""For one theory: each counted answered cell, and every OTHER non-fixture theory whose chi2 on that eval is the same
to a relative tolerance (default 1e-4, the scoreboard's 'identical' test; pass a second argument for a looser one).
The scoreboard tests identity against the status quo only; this lists identity with any row.
Usage: python3 review/identical_to_whom.py THEORY [tolerance]"""
import json, glob, os, sys
me = sys.argv[1]; tol = float(sys.argv[2]) if len(sys.argv) > 2 else 1e-4
import yaml
counted = {}
for f in glob.glob('evals/*/*/eval.yaml'):
    spec = yaml.safe_load(open(f)); counted[spec['id'].replace('/', '__')] = spec.get('counts', True)
def cell(t, e):
    p = f'results/{t}/{e}.json'
    if not os.path.exists(p): return None
    d = json.load(open(p)); s = (d.get('score') or {}).get('all') or {}
    if not d.get('implemented') or s.get('verdict') not in ('PASS', 'FAIL', 'TENSION', 'PARTIAL'): return None
    return s, d.get('flags') or []
others = [os.path.basename(p) for p in glob.glob('results/*') if not os.path.basename(p).startswith('_') and os.path.basename(p) != me]
n = same_sq = same_other = 0
for f in sorted(glob.glob(f'results/{me}/*.json')):
    e = os.path.basename(f)[:-5]
    c = cell(me, e)
    if c is None or not counted.get(e, True): continue
    s, flags = c; n += 1; twins = []
    for t in sorted(others):
        o = cell(t, e)
        if o and o[0]['n'] == s['n'] and abs(o[0]['chi2'] - s['chi2']) <= tol * max(1.0, abs(o[0]['chi2'])): twins.append(t)
    if 'status-quo' in twins: same_sq += 1
    elif twins: same_other += 1
    print(f"{e:44s} {s['verdict']:8s} {100*s['closeness']:5.1f}%  {'= ' + ', '.join(twins) if twins else 'no twin'}   [{','.join(flags)}]")
print(f"{me}: {n} counted answers; {same_sq} identical to status-quo; {same_other} more identical to some other row; {n - same_sq - same_other} with no twin (tolerance {tol})")
