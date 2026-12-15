#!/usr/bin/env python3
"""Compact view of scoreboard/scoreboard.json: review/board.py theory [theory ...]"""
import json, sys, math
from pathlib import Path
d = json.load(open(Path(__file__).resolve().parents[1] / 'scoreboard' / 'scoreboard.json'))
ths = sys.argv[1:] or ['status-quo', 'fluid4d', 'asymmetric-tensor']
evs = [e['id'] for e in d['evals']]
def fmt(c):
    if c is None: return '-'
    v = c.get('verdict')
    if v in ('ABSTAIN', None) : return v or '-'
    s = f"{v} {100*c.get('closeness', float('nan')):.0f}% x2/dof={c.get('chi2_per_dof', float('nan')):.3g} n={c.get('n')}"
    if c.get('sigma') == c.get('sigma') and c.get('sigma') is not None: s += f" sig={c['sigma']:.2f}"
    if c.get('flags'): s += ' ' + ','.join(c['flags'])
    for k in ('own_sigma_verdict', 'within_own', 'own'):
        if k in c: s += f" own={c[k]}"
    return s
for e in evs:
    print(e)
    for t in ths:
        c = d['cells'].get(f'{t}::{e}')
        print('    %-22s %s' % (t, fmt(c)))
