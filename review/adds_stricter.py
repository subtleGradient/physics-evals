#!/usr/bin/env python3
"""The 'solid' closeness of index.html under a stricter reading of 'adds': a counted answer adds only where the
status quo is silent or gets a WORSE strict verdict (relation 'better' or 'reference_silent'), and the cell is the
row's own (no borrows: flag, no twin, not marked not_its_own).  The page's rule at 6485761 also counts cells with
the SAME verdict as the status quo's, which lets a worse fit with the same FAIL (bohr) or the same PASS to the
fourth decimal (teves, polarizable-vacuum) count as adding.  Prints both, per theory, with the cells.
Reads scoreboard/scoreboard.json and, for the matched bits of each cell, results/.  Usage: python3 review/adds_stricter.py"""
import json
b = json.load(open('scoreboard/scoreboard.json'))
cells = b['cells']; counted = [e['id'] for e in b['evals'] if e.get('counts', True)]
packs = sorted({e.split('/')[0] for e in counted})
ref = b['reference']
avail = {p: 0.0 for p in packs}
# available bits per pack from the reference row's pack table
rows = {r['theory']: r for r in b['theories']}
for p in packs: avail[p] = rows[ref]['packs'][p]['available']
out = []
for name, row in rows.items():
    if name == ref or row['kind'] in ('status-quo-part',) or name.startswith('_cheat'): continue
    strict = {p: 0.0 for p in packs}; which = []
    for e in counted:
        c = cells.get(f'{name}::{e}')
        if not c or c.get('verdict') not in ('PASS', 'TENSION', 'FAIL', 'PARTIAL'): continue
        own = not any(f.startswith('borrows:') for f in c.get('flags', [])) and not c.get('twins') and not c.get('not_its_own')
        if own and c.get('versus_reference') in ('better', 'reference_silent'):
            bits = json.load(open(f"results/{name}/{e.replace('/', '__')}.json"))['score']['all']['matched_bits']
            strict[e.split('/')[0]] += max(0.0, bits); which.append(f"{e}[{c['verdict']},{c.get('versus_reference')}{',' + '+'.join(c.get('flags', [])) if c.get('flags') else ''}]")
    s = sum(strict[p] / avail[p] for p in packs if avail[p] > 0) / len(packs)
    out.append((s, name, row.get('distinct_breadth') or 0.0, row['knob_bits'] + row['runtime_fit_bits'], which))
for s, name, page, bits, which in sorted(out, reverse=True)[:24]:
    print(f"{name:28s} page 'adds' {100*page:5.1f}%   stricter {100*s:5.1f}%   told {bits:6.0f}   " + '; '.join(which)[:400])
