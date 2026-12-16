
import json, sys
s=json.load(open('/home/model/physics-evals/scoreboard/scoreboard.json'))
counted={e['id'] for e in s['evals'] if e['counts']}
for name in sys.argv[1:]:
    print('==', name)
    for k,c in sorted(s['cells'].items()):
        t,e=k.split('::')
        if t!=name or c['verdict'] in ('ABSTAIN',): continue
        tr=(c.get('probes') or {}).get('trace')
        print(f"{e:46s} {'C' if e in counted else '-'} {c['verdict']:8s} {('m' if c.get('marginal') else ' ')} sig={c.get('sigma')} own_code={c.get('own_code')} vs={c.get('versus_reference')} not_own={c.get('not_its_own')} flags={c.get('flags')} trace={'y' if tr else 'n'}")
