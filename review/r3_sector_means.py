
"""Sensitivity of the pack mean ('breadth') to the pack taxonomy and to the three-counted-evals rule.
Reads scoreboard/scoreboard.json; prints, per row, the mean closeness (a) over counted packs as the board does,
(b) over all packs with any counted eval, previews included, (c) over sectors, with gravity|dynamics|lorentz|mechanics
merged, quantum|atomic merged, electromagnetism|devices merged."""
import json, sys
s=json.load(open('/home/model/physics-evals/scoreboard/scoreboard.json'))
evals={e['id']:e for e in s['evals']}
cells=s['cells']
names=[t['theory'] for t in s['theories']]
avail={}
for k,c in cells.items():
    t,e=k.split('::')
import collections
# available bits per eval: take from theory packs is not per eval; recompute from result files
import glob, os
ab={}
for f in glob.glob('/home/model/physics-evals/results/*/*.json'):
    try: d=json.load(open(f))
    except Exception: continue
    sc=d['score']['all']
    if sc.get('cases') and sc.get('available_bits',0)>0:
        ab[d['eval']]=max(ab.get(d['eval'],0), sc['available_bits'])
mb={}
for f in glob.glob('/home/model/physics-evals/results/*/*.json'):
    try: d=json.load(open(f))
    except Exception: continue
    sc=d['score']['all']
    if sc['verdict'] in ('PASS','PARTIAL','TENSION','FAIL'):
        mb[(d['theory'],d['eval'])]=sc['matched_bits']
SECTOR={'gravity':'gravitation','dynamics':'gravitation','lorentz':'gravitation','mechanics':'gravitation','quantum':'quantum+atomic','atomic':'quantum+atomic','electromagnetism':'em+devices','devices':'em+devices'}
def mean(theory, ids, group):
    m=collections.defaultdict(float); a=collections.defaultdict(float)
    for e in ids:
        g=group(e.split('/')[0]); a[g]+=ab.get(e,0); m[g]+=mb.get((theory,e),0)
    vals=[m[g]/a[g] for g in a if a[g]>0]
    return sum(vals)/len(vals) if vals else float('nan'), len(vals)
counted_board=[e for e,v in evals.items() if v['counts']]
# 'counts' in scoreboard.json is already after the preview rule; previews: evals in preview packs that are counts:true in eval.yaml
import yaml
raw_counted=[]
for e in evals:
    try: spec=yaml.safe_load(open(f'/home/model/physics-evals/evals/{e}/eval.yaml'))
    except Exception: continue
    if spec.get('counts',True): raw_counted.append(e)
show=sys.argv[1:] or ['status-quo','general-relativity','lambda-cdm','standard-model','fluid4d','asymmetric-tensor-fork','asymmetric-tensor','_patchwork','string-theory','superfluid-dark-matter','teves','mond','newton','classical-electrodynamics','quantum-theory']
print('counted on board', len(counted_board), 'counts:true in yaml', len(raw_counted), 'preview packs', s['preview_packs'])
print(f"{'row':28s} board-packs  all-packs(+previews)  sectors(board)  sectors(+previews)")
for t in show:
    a,na=mean(t,counted_board,lambda p:p); b,nb=mean(t,raw_counted,lambda p:p)
    c,nc=mean(t,counted_board,lambda p:SECTOR.get(p,p)); d,nd=mean(t,raw_counted,lambda p:SECTOR.get(p,p))
    print(f"{t:28s} {a:.3f} ({na})   {b:.3f} ({nb})          {c:.3f} ({nc})     {d:.3f} ({nd})")
