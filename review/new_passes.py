
import json,subprocess,glob,yaml,os,sys
os.chdir(os.path.expanduser('~/physics-evals'))
s=json.load(open('scoreboard/scoreboard.json'))
ev={e['id']:e for e in s['evals']}
new=set()
for f in glob.glob('evals/*/*/eval.yaml'):
    t=subprocess.run(['git','log','--diff-filter=A','--format=%ad','--date=format:%m-%d %H:%M','--',f],capture_output=True,text=True).stdout.strip().split(chr(10))[-1]
    if not t or t>='12-16 01:30': new.add(yaml.safe_load(open(f))['id'])
prev=set(s['preview_packs'])
for th in sys.argv[1:] or ['status-quo']:
    cells={k.split('::')[1]:v for k,v in s['cells'].items() if k.startswith(th+'::')}
    old_pass=[e for e,c in cells.items() if c['verdict']=='PASS' and ev[e]['counts'] and e not in new and e.split('/')[0] not in prev]
    new_pass=[e for e,c in cells.items() if c['verdict']=='PASS' and ev[e]['counts'] and e in new]
    print(th,'| scoreboard of',s['generated'],'| old counted PASS (non-preview packs):',len(old_pass),'| new counted PASS:',len(new_pass),'of which selected:',sum('selected' in (cells[e]['flags'] or []) for e in new_pass))
    for e in sorted(new_pass): print('   new',e,cells[e]['flags'],'PREVIEW PACK' if e.split('/')[0] in prev else '', 'marginal' if cells[e].get('marginal') else '', (cells[e].get('reason') or '')[:60])
