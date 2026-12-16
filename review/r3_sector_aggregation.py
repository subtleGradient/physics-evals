
"""How the sector mean depends on how packs are merged into a sector.
(a) as the board does it: matched bits over available bits of the whole sector (the pack with more data points dominates);
(b) the mean of the sector's pack closenesses.  Reads scoreboard/scoreboard.json."""
import json, sys
sys.path.insert(0, '.')
from harness import sharing
s = json.load(open('scoreboard/scoreboard.json'))
packs = s['packs']
sectors = sorted({sharing.SECTORS.get(p, p) for p in packs})
ref = next(t for t in s['theories'] if t['theory'] == s['reference'])
print('available bits per pack:', {p: round(ref['packs'][p]['available']) for p in packs})
rows = []
for t in s['theories']:
    a = b = 0.0
    for sec in sectors:
        ps = [p for p in packs if sharing.SECTORS.get(p, p) == sec]
        m = sum(max(0.0, t['packs'].get(p, {}).get('matched', 0.0)) for p in ps); av = sum(t['packs'].get(p, {}).get('available', 0.0) for p in ps)
        a += (m / av if av else 0.0) / len(sectors)
        b += sum(max(0.0, t['packs'].get(p, {}).get('closeness') or 0.0) for p in ps) / len(ps) / len(sectors)
    rows.append((t['theory'], a, b))
show = sys.argv[1:] or ['status-quo','_patchwork','asymmetric-tensor-fork','superfluid-dark-matter','lambda-cdm','teves','asymmetric-tensor','fluid4d','string-theory','general-relativity','mond','verlinde-emergent','conformal-gravity','timescape','w0wa-cdm','milne','rh-ct','standard-model','classical-electrodynamics']
print(f"{'row':28s} bits-weighted   mean of packs")
for name, a, b in sorted(rows, key=lambda r: -r[2]):
    if name in show: print(f"{name:28s} {a:.3f}           {b:.3f}")
