#!/usr/bin/env python3
"""Print, for some theories and packs, verdict / closeness / stated-sigma verdict / vagueness / flags from results/."""
import json, glob, sys
theories = sys.argv[1].split(',')
packs = sys.argv[2].split(',')
for t in theories:
    for p in packs:
        for f in sorted(glob.glob(f'results/{t}/{p}__*.json')):
            d = json.load(open(f)); name = f.split('/')[-1][:-5]
            if not d.get('implemented'):
                print(f'{t:24s} {name:42s} --'); continue
            s = (d.get('score') or {}).get('all') or {}
            st = s.get('stated') or {}
            h = ((d.get('score') or {}).get('holdout') or {})
            print(f"{t:24s} {name:42s} {str(s.get('verdict')):8s} close={100*(s.get('closeness') or 0):6.1f}% sig={s.get('sigma') if s.get('sigma') is None else round(s.get('sigma'),1)} chi2/dof={s.get('chi2_per_dof') and float('%.3g'%s.get('chi2_per_dof'))} n={s.get('n')} own={st.get('verdict')} vague={st.get('vagueness') and round(st.get('vagueness'),2)} hold={h.get('verdict')} v={d.get('theory_version')} {','.join(d.get('flags') or [])}")
