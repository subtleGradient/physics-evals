#!/usr/bin/env python3
"""For some theories: per pack, how many evals are answered / declined / not implemented, verdict counts, mean closeness
(unanswered = 0).  Reads results/.  Usage: python3 review/scope_by_pack.py theory1,theory2,..."""
import json, glob, sys, collections, os
packs = ['gravity','dynamics','lorentz','cosmology','galaxies','atomic','nuclear','particle','matter']
for t in sys.argv[1].split(','):
    line = f'{t:24s}'
    for p in packs:
        c = collections.Counter(); cl = []
        for f in sorted(glob.glob(f'results/{t}/{p}__*.json')):
            d = json.load(open(f))
            s = (d.get('score') or {}).get('all') or {}
            if not d.get('implemented'): c['-'] += 1; cl.append(0); continue
            v = s.get('verdict') or '?'
            c[{'PASS':'P','FAIL':'F','TENSION':'T','ABSTAIN':'a','PARTIAL':'p','ERROR':'E'}.get(v, v)] += 1
            cl.append(s.get('closeness') or 0)
        line += f" | {p[:4]} {''.join(k+str(n) for k,n in sorted(c.items())):14s} {100*sum(cl)/max(1,len(cl)):3.0f}%"
    print(line)
