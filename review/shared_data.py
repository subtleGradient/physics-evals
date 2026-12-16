
import glob,os,yaml,collections
os.chdir(os.path.expanduser('~/physics-evals'))
by=collections.defaultdict(list)
for f in sorted(glob.glob('evals/*/*/eval.yaml')):
    y=yaml.safe_load(open(f))
    for d in y.get('data') or []:
        p=d.get('path')
        if p: by[p].append((y['id'],y.get('counts',True)))
for p,l in sorted(by.items()):
    if len(l)>1 and not any(k in p for k in ['codata','pdg-2025/','iaea-livechart/ground']):
        print(p); [print('     ',a,'' if c else '(not counted)') for a,c in l]
