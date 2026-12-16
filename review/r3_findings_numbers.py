
"""Numbers of scoreboard/FINDINGS.md recomputed from scoreboard/scoreboard.json (review of the draft of 22:06 PST)."""
import json, sys
from collections import Counter, defaultdict
s = json.load(open('scoreboard/scoreboard.json'))
print('generated', s['generated'], 'commit', s['commit'])
evals = {e['id']: e for e in s['evals']}
counted = [e for e in evals if evals[e]['counts']]
print('evals', len(evals), 'counted', len(counted), 'packs', s['packs'], 'preview', s['preview_packs'], 'sectors', s.get('sectors'))
print('counted by era', Counter(evals[e]['era'] for e in counted))
rows = {t['theory']: t for t in s['theories']}
cells = s['cells']
def cell(t, e): return cells.get(f'{t}::{e}')
def firm(c): return c and c['verdict'] == 'PASS' and not c.get('marginal')
def summary(t):
    r = rows[t]; v = r['versus_reference']
    ca = Counter(); fails = []; answers = 0
    for e in counted:
        c = cell(t, e)
        if not c or c['verdict'] in ('ABSTAIN', 'ERROR'): continue
        answers += 1
        if firm(c): ca[c.get('counts_as')] += 1
        if c['verdict'] == 'FAIL': fails.append((e, round(c.get('sigma') or 0, 1)))
    return r, v, ca, fails, answers
for t in ['status-quo', 'general-relativity', 'lambda-cdm', 'fluid4d', 'asymmetric-tensor-fork', 'asymmetric-tensor', '_patchwork', '_nothing_happens', 'string-theory', 'loop-quantum-gravity', 'mond', 'starobinsky-inflation', 'w0wa-cdm', 'chaplygin-gas', 'string-swampland', 'timescape', 'lib-astropy-cosmology', 'superfluid-dark-matter']:
    if t not in rows: print(t, 'NOT ON BOARD'); continue
    r, v, ca, fails, answers = summary(t)
    print(f"== {t}: N={r.get('N')} S={r.get('S')} counted_PASS={r.get('counted_PASS')} answers={answers} firm by counts_as={dict(ca)} FAIL={len(fails)} desc_kbit={r['description_bits']/1000:.1f} own_kbit={r['metadata']['own_code_bits']/1000:.1f} lent_kbit={r['metadata']['borrowed_code_bits']/1000:.1f} unseen={r.get('unseen_share')} strip={r.get('sector_strip')} sharing={ {k: (round(x,2) if isinstance(x,float) else x) for k,x in (r.get('sharing') or {}).items() if k in ('shared_core','imported_share','borrowed_share','retyped_share')} }")
    if t in ('fluid4d', 'asymmetric-tensor-fork', 'asymmetric-tensor'):
        print('   counted FAILs:', fails)
        print('   own firm cells:', [(e, cell(t,e).get('flags')) for e in counted if firm(cell(t,e)) and cell(t,e).get('counts_as') == 'own'])
others = [t for t in rows if rows[t]['kind'] not in ('status-quo', 'status-quo-part', 'fixture', 'engineering') and not t.startswith('_')]
Ns = sorted(((rows[t].get('N') or 0, t) for t in others), reverse=True)
print('other theories:', len(others), '| top N:', Ns[:8], '| N == 0:', sum(1 for n, t in Ns if n == 0))
print('kinds:', Counter(r['kind'] for r in rows.values()))
two = [t for t in rows if isinstance(rows[t].get('sector_strip'), dict) and sum(1 for x in rows[t]['sector_strip'].values() if x == 'own') >= 2]
print('rows with own in >= 2 areas:', [(t, rows[t]['kind']) for t in two])
print('rows with shared_core > 0:', [(t, rows[t]['sharing'].get('shared_core')) for t in rows if (rows[t].get('sharing') or {}).get('shared_core')])
beyond = [(t, rows[t]['versus_reference']['distinct_firm_pass']) for t in others if rows[t]['versus_reference']['distinct_firm_pass']]
print('beyond the status quo:', beyond)
sq = 'status-quo'
for era in ['newton', 'electric', 'einstein', 'nuclear', 'modern']:
    ids = [e for e in counted if evals[e]['era'] == era]
    f = [e for e in ids if firm(cell(sq, e))]
    known = [e for e in f if cell(sq, e).get('counts_as') == 'known']
    print(era, 'counted', len(ids), 'status-quo firm', len(f), 'known beforehand', len(known))
print('status-quo cells known beforehand (firm):', sum(1 for e in counted if firm(cell(sq,e)) and cell(sq,e).get('counts_as')=='known'), '| constant:', sum(1 for e in counted if firm(cell(sq,e)) and cell(sq,e).get('counts_as')=='constant'))
nh = '_nothing_happens'
if nh in rows: print(nh, 'firm on counted:', sum(1 for e in counted if firm(cell(nh, e))))
