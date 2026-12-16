
import json, sys
sys.path.insert(0,'/home/model/physics-evals')
s=json.load(open('/home/model/physics-evals/scoreboard/scoreboard.json'))
counted={e['id'] for e in s['evals'] if e['counts']}
name=sys.argv[1]
served={}
for k,c in s['cells'].items():
    t,e=k.split('::')
    if t!=name or e not in counted or c['verdict'] in ('ABSTAIN','ERROR'): continue
    tr=(c.get('probes') or {}).get('trace') or {}
    for label,nums in tr.items():
        for n in nums: served.setdefault((label,n),set()).add(e.split('/')[0])
from collections import Counter
byfile=Counter(); shared=Counter()
for (label,n),packs in served.items():
    byfile[label]+=1
    if len(packs)>=2: shared[label]+=1
for f in sorted(byfile): print(f, byfile[f], 'lines; shared by >=2 packs:', shared[f])
for (label,n),packs in sorted(served.items()):
    if len(packs)>=2: print('  ', label, n, sorted(packs))
