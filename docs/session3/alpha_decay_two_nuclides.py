"""Scratch check for evals/radiation/alpha-decay-half-lives/README.md (fixer-1, session 3): the two nuclides on which
the ICRP-107 table (row eng-radioactivedecay) and the eval's ENSDF targets disagree, and every answering row scored
with and without them.  Reads results/<row>/radiation__alpha-decay-half-lives.json, so run the rows first:

    ./pe run -t eng-radioactivedecay -t status-quo -t geiger-nuttall-law -e radiation/alpha-decay-half-lives --no-probes --no-board -j 1
    python3 docs/session3/alpha_decay_two_nuclides.py

Changes nothing."""
import json, sys, copy, math
import pathlib, os
os.chdir(pathlib.Path(__file__).resolve().parents[2])
sys.path.insert(0, '.')
from harness import evalspec, scoring
ev = evalspec.load('radiation/alpha-decay-half-lives')
cases = {c['id']: c for c in ev.cases}
TWO = ['146Sm', '190Pt']
def answers_of(row):
    j = json.load(open(f'results/{row}/radiation__alpha-decay-half-lives.json'))
    out = {}
    for cid, a in j['answers'].items():
        if isinstance(a, dict) and 'alpha_half_life_s' in a: out[cid] = {'outputs': a}
        else: out[cid] = {'abstain': str(a)[:80]}
    return out, j
for row in ['eng-radioactivedecay', 'status-quo', 'geiger-nuttall-law']:
    ans, j = answers_of(row)
    if row == 'eng-radioactivedecay':
        print('raw answer sample:', {k: j['answers'][k] for k in list(j['answers'])[:3]}, [ (k, v) for k, v in j['answers'].items() if 'alpha_half_life_s' not in v][:2])
    for cid in TWO:
        c = cases[cid]; t = c['targets']['alpha_half_life_s']; s = c['sigma']['alpha_half_life_s']
        a = ans[cid].get('outputs', {}).get('alpha_half_life_s')
        print(row, cid, 'split', c['split'], 'target %.6g s' % t, 'sigma %.3g s (%.1f%%)' % (s, 100*s/t), 'meta', c['meta']['half_life_s'], c['meta']['half_life_unc_s'], c['meta']['alpha_branch_percent'],
              'answer', a, ('ratio-1 = %+.1f%%' % (100*(a/t-1)) if a else ''), ('z_log10 = %.1f' % (math.log10(a/t)/(s/t/math.log(10))) if a else ''))
    for label, keep in [('all 100', lambda cid: True), ('without 146Sm, 190Pt', lambda cid: cid not in TWO)]:
        sub = copy.copy(ev); sub.cases = [c for c in ev.cases if keep(c['id'])]
        res = scoring.score_eval(sub, {k: v for k, v in ans.items() if keep(k)})
        res = res.get('score', res)
        for split in ('all', 'holdout'):
            s = res[split]
            print('  ', row, label, split, 'answered', s['answered'], 'of', s['cases'], 'chi2/dof %.4g' % s['chi2_per_dof'], 'closeness %.1f%%' % (100*s['closeness']), 'max|z| %.1f' % s['max_abs_z'], s['verdict'], s.get('verdict_answered'))
