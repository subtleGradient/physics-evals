
"""What the page's leading measure (mean closeness over sectors) is made of, row by row.
For each row: the sector mean as the board computes it; the same counting only cells whose verdict is PASS or
TENSION; the same counting only firm passes; and the mean over sectors of (firm passes / counted evals).
Reads scoreboard/scoreboard.json and results/.  Usage: python3 review/r3_lead_measure.py [rows...]"""
import json, glob, sys, collections
sys.path.insert(0, '.')
from harness import sharing
s = json.load(open('scoreboard/scoreboard.json'))
counted = [e['id'] for e in s['evals'] if e['counts']]
cells = s['cells']
avail, matched = {}, {}
for f in glob.glob('results/*/*.json'):
    if f.endswith('_skeleton.json'): continue
    try: d = json.load(open(f))
    except Exception: continue
    sc = d['score']['all']
    if sc.get('cases') and sc.get('available_bits', 0) > 0:
        avail[d['eval']] = max(avail.get(d['eval'], 0), sc['available_bits'])
    if sc['verdict'] in ('PASS', 'PARTIAL', 'TENSION', 'FAIL'):
        matched[(d['theory'], d['eval'])] = max(0.0, sc['matched_bits'])
sectors = sorted({sharing.sector_of(e) for e in counted})
def row(t):
    out = {}
    for mode in ('all', 'pass_or_tension', 'firm', 'firm_not_twin'):
        vals = []
        for sec in sectors:
            a = m = 0.0
            for e in counted:
                if sharing.sector_of(e) != sec: continue
                a += avail.get(e, 0.0)
                c = cells.get(f'{t}::{e}')
                if not c or (t, e) not in matched: continue
                firm = c['verdict'] == 'PASS' and not c.get('marginal')
                twin = bool(c.get('not_its_own')) or any(x.startswith('borrows:') for x in c.get('flags', []))
                ok = (mode == 'all' or (mode == 'pass_or_tension' and c['verdict'] in ('PASS', 'TENSION')) or (mode == 'firm' and firm)
                      or (mode == 'firm_not_twin' and firm and (not twin or t == s['reference'])))
                if ok: m += matched[(t, e)]
            vals.append(m / a if a else 0.0)
        out[mode] = sum(vals) / len(vals)
    share = []
    for sec in sectors:
        ids = [e for e in counted if sharing.sector_of(e) == sec]
        n = sum(1 for e in ids if (cells.get(f'{t}::{e}') or {}).get('verdict') == 'PASS' and not (cells.get(f'{t}::{e}') or {}).get('marginal'))
        share.append(n / len(ids))
    out['firm_share'] = sum(share) / len(share)
    out['fails'] = sum(1 for e in counted if (cells.get(f'{t}::{e}') or {}).get('verdict') == 'FAIL')
    return out
rows = sys.argv[1:] or [t['theory'] for t in s['theories'] if not t['theory'].startswith('_cheat')]
table = [(t, row(t)) for t in rows]
table.sort(key=lambda x: -x[1]['all'])
print('sectors:', sectors, '| counted evals:', len(counted))
print(f"{'row':30s} as-board  pass/tension-only  firm-only  firm-not-twin  firm-share  FAILs")
for t, r in table[:int(30)]:
    print(f"{t:30s} {r['all']:.3f}     {r['pass_or_tension']:.3f}              {r['firm']:.3f}      {r['firm_not_twin']:.3f}          {r['firm_share']:.3f}       {r['fails']}")
