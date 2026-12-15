#!/usr/bin/env python3
"""Give status-quo what mond was given: one number fitted on the dev split of galaxies/sparc-rotation-curves.

mond fits a0 on the dev split (theories/mond/derivations/fit_a0.py, pooled chi-squared of the eval).
status-quo takes its ten halo numbers from a published relation and fits none of them to SPARC.
Here the normalisation of the halo mass (smhm_norm, one number for all galaxies) is moved to minimise
the same dev-split pooled chi-squared, once with the declared concentration and once with a second
number (conc_z0) also fitted; the result is then scored on all galaxies and on the holdout.

    python3 review/status_quo_one_number_fit.py
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from review.direct import Direct

t = Direct("status-quo")
base = t.parameters["smhm_norm"]
E = "galaxies/sparc-rotation-curves"

def row(label, **kw):
    s = t.score(E, **kw)
    a, d, h = s["all"], s["dev"], s["holdout"]
    print(f"{label:44s} all: {a['verdict']:8s} median {a['median_case_chi2_per_n']:.2f} pooled {a['chi2_per_dof']:.2f} | dev pooled {d['chi2_per_dof']:.2f} | holdout: median {h['median_case_chi2_per_n']:.2f} pooled {h['chi2_per_dof']:.2f}")
    return d["chi2"]

row("as declared (nothing fitted to SPARC)")
shifts = np.round(np.arange(-0.6, 0.21, 0.05), 2)
best = min(shifts, key=lambda x: t.score(E, smhm_norm=base + x)["dev"]["chi2"])
row(f"halo-mass shift fitted on dev: {best:+.2f} dex", smhm_norm=base + best)
grid = [(x, c) for x in shifts for c in (5.0, 6.0, 7.0, 8.0, 9.0, 10.9, 13.0)]
bx, bc = min(grid, key=lambda g: t.score(E, smhm_norm=base + g[0], conc_z0=g[1])["dev"]["chi2"])
row(f"shift and concentration fitted: {bx:+.2f} dex, c = {bc}", smhm_norm=base + bx, conc_z0=bc)
for e in ("galaxies/sparc-btfr", "galaxies/kids-lensing-rar"):
    for label, kw in (("declared", {}), ("one number", {"smhm_norm": base + best}), ("two numbers", {"smhm_norm": base + bx, "conc_z0": bc})):
        s = t.score(e, **kw)["all"]
        print(f"   {e:28s} {label:12s} {s['verdict']:8s} chi2/dof {s['chi2_per_dof']:.2f} ({s['sigma']:.1f} sigma)")
