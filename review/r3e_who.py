
import json,glob,os,yaml,subprocess,sys
os.chdir(os.path.expanduser('~/physics-evals'))
new=[]
for f in sorted(glob.glob('evals/*/*/eval.yaml')):
    y=yaml.safe_load(open(f))
    t=subprocess.run(['git','log','--diff-filter=A','--format=%ad','--date=format:%m-%d %H:%M','--',f],capture_output=True,text=True).stdout.strip().split('\n')[-1]
    if t and t<'12-16 01:30': continue
    new.append(y)
for th in sys.argv[1:]:
    print('==',th)
    for y in new:
        r=f"results/{th}/"+y['id'].replace('/','__')+'.json'
        if os.path.exists(r):
            d=json.load(open(r))
            if d.get('implemented'):
                a=d['score'].get('all',{})
                print('  ',y['id'],'counts',y.get('counts',True),a.get('verdict'),'chi2/dof',a.get('chi2_per_dof'),d.get('flags'),'sel' if th in (y.get('selected_for') or []) else '')
