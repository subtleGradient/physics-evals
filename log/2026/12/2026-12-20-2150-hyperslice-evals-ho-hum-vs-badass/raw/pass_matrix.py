import json,glob,os,re,collections
tags={}
for y in glob.glob('theories/*/theory.yaml'):
    t=y.split('/')[1]; s=open(y).read()
    m=re.search(r'^tags:\s*\[(.*?)\]',s,re.M); tags[t]=m.group(1) if m else ''
    k=re.search(r'^kind:\s*(\S+)',s,re.M); tags[t]+=' kind:'+(k.group(1) if k else '?')
rows=collections.defaultdict(lambda: collections.Counter()); who=collections.defaultdict(list)
for f in glob.glob('results/*/*.json'):
    t=f.split('/')[1]
    if t.startswith('_') : continue
    try: d=json.load(open(f))
    except: continue
    v=d['score']['all'].get('verdict'); e=d['eval']
    eng='kind:engineering' in tags.get(t,'')
    rows[e][v+('-eng' if eng else '')]+=1
    if v=='PASS' and not eng: who[e].append(t+('*' if 'blessed' in tags.get(t,'') else ''))
for e in sorted(rows):
    c=rows[e]
    print(f"{e:48s} P{c['PASS']:3d} F{c['FAIL']:3d} T{c['TENSION']:3d} A{c['ABSTAIN']:3d} engP{c['PASS-eng']} | blessedP:{','.join(x for x in who[e] if x.endswith('*'))}")
