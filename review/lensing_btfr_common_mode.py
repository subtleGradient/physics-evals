#!/usr/bin/env python3
"""galaxies/lensing-btfr and lensing-circular-velocity: what the first-run verdicts become if the authors' 0.1 dex
mass-to-light systematic is treated as ONE offset common to all seven stacks (profiled with its prior) instead of
being added in quadrature to every stack as if independent (what the evals do; their theory_laden says so).

Inputs: the measured speeds and statistical errors of data/mistele2024/paper_values.yaml (Table 2 of arXiv:2406.09685)
and the theories' answers as printed in the first-run tables of the two eval READMEs (commit 8baf187).
Not a re-scoring by the harness: a check of how much the verdicts depend on that one modelling choice.
Run from the repository root: python3 review/lensing_btfr_common_mode.py"""
import math, yaml
import numpy as np
doc = yaml.safe_load(open('data/mistele2024/paper_values.yaml'))
answers = {
 300: {'verlinde-emergent': [118,166,199,237,168,201,247], 'mond': [116,163,194,229,165,196,239], 'fluid4d': [110,155,184,218,157,187,228],
       'asymmetric-tensor-fork': [110,154,182,213,155,184,222], 'status-quo': [107,166,242,376,168,229,348]},
 1000: {'verlinde-emergent': [117,164,195,231,166,198,241], 'mond': [116,162,192,226,164,194,236], 'fluid4d': [110,154,182,215,156,185,225],
        'asymmetric-tensor-fork': [110,154,182,213,155,184,222], 'status-quo': [92,145,217,349,147,204,321]},
}
for rmax, table in answers.items():
    rows = [r for r in doc['table2'] if r['r_max_kpc'] == rmax and r['sample'] in ('LTG', 'ETG')]
    v = np.array([r['v_flat_kms'] for r in rows]); e = np.array([r['e_v_flat_kms'] for r in rows]); m = np.array([r['log10_mb_msun'] for r in rows])
    slope = np.polyfit(m, np.log10(v), 1)[0]
    sys_dex = slope * doc['values']['mass_to_light_systematic_dex']['value']          # on log10 V
    stat_dex = e / v / math.log(10)
    print(f"R < {rmax} kpc: slope {slope:.3f}, common systematic {sys_dex:.4f} dex in speed ({100*(10**sys_dex-1):.1f}%)")
    for name, a in table.items():
        d = np.log10(np.array(a, float)) - np.log10(v)
        independent = float(np.sum(d**2 / (stat_dex**2 + sys_dex**2))) / 7
        # one common offset o with Gaussian prior sys_dex, profiled: chi2 = sum (d - o)^2/stat^2 + o^2/sys^2
        w = 1 / stat_dex**2
        o = float(np.sum(w * d) / (np.sum(w) + 1 / sys_dex**2))
        common = float(np.sum(w * (d - o)**2) + o**2 / sys_dex**2) / 7
        band = lambda x: 'PASS' if x <= 2 else 'TENSION' if x <= 4 else 'FAIL'
        print(f"   {name:24s} per-stack in quadrature (the eval): chi2/7 = {independent:5.2f} {band(independent):8s} | one common offset: chi2/7 = {common:5.2f} {band(common):8s} (offset {100*(10**o-1):+.1f}% = {o/sys_dex:+.1f} sigma_sys; mean miss {100*(10**d.mean()-1):+.1f}%)")
