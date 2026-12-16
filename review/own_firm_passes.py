#!/usr/bin/env python3
"""Which cells make up the column 'own firm passes that could have failed' of index.html, per theory.
Reads scoreboard/scoreboard.json (cells carry 'versus_reference' and flags).  Usage: python3 review/own_firm_passes.py [theory ...]"""
import json, sys
b = json.load(open('scoreboard/scoreboard.json'))
cells = b['cells']; counted = {e['id'] for e in b['evals'] if e.get('counts', True)}
want = sys.argv[1:]
rows = {r['theory']: r for r in b['theories']}
for name, row in rows.items():
    if want and name not in want: continue
    if not want and (name.startswith('_') or row['kind'] in ('status-quo',)): continue
    mine = []
    for key, c in cells.items():
        t, e = key.split('::')
        if t != name or e not in counted: continue
        if c.get('verdict') == 'PASS' and not c.get('marginal') and c.get('versus_reference') not in (None, 'identical'):
            mine.append(f"{e}[{c.get('versus_reference')}{';' + ','.join(c.get('flags', [])) if c.get('flags') else ''}{';twin=' + ','.join(c['twins']) if c.get('twins') else ''}]")
    v = row.get('versus_reference', {})
    if mine or want:
        print(f"{name:28s} distinct_firm_pass={v.get('distinct_firm_pass')} differ_firm_pass={v.get('differ_firm_pass')}: " + '; '.join(mine))
