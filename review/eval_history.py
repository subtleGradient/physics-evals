
import glob,os,yaml,subprocess
os.chdir(os.path.expanduser('~/physics-evals'))
def git(*a): return subprocess.run(['git',*a],capture_output=True,text=True).stdout
for f in sorted(glob.glob('evals/*/*/eval.yaml')):
    d=os.path.dirname(f)
    log=git('log','--format=%h %ad','--date=format:%m-%d %H:%M:%S','--',d).strip().split('\n')
    if not log or not log[0]: print(d,'UNCOMMITTED'); continue
    first=log[-1].split()[0]; t=' '.join(log[-1].split()[1:])
    if t<'12-16 01:30': continue
    files=git('show','--stat','--format=','--name-only',first).split()
    th=sorted(set(x.split('/')[1] for x in files if x.startswith('theories/')))
    later=[]
    for l in log[:-1]:
        h=l.split()[0]
        diff=git('show','--format=',h,'--',d+'/eval.yaml',d+'/build.py')
        ch=[x for x in diff.split('\n') if (x.startswith('+') or x.startswith('-')) and not x.startswith('+++') and not x.startswith('---')]
        key=[x for x in ch if any(k in x for k in ['sigma','counts','p_min','chi2_per_dof_max','selected_for','CASES','error','prior'])]
        if ch: later.append((h,len(ch),len(key)))
    print(d.replace('evals/',''),'| first',first,t,'| theories in same commit:',th or '-', '| later edits of eval.yaml/build.py (commit, lines, key lines):',later or '-')
