#!/usr/bin/env python3
"""audit-rows-b: mog-stvg with the two printed parameter pairs of Moffat 2005 (arXiv:gr-qc/0506021, p.10).

Eq. (59): M0 = 9.60e11 Msun, r0 = 13.92 kpc "for all LSB and HSB galaxies" (what the row uses for every galaxy).
Eq. (60): M0 = 2.40e11 Msun, r0 = 6.96 kpc for dwarf galaxies.  The source does not say which galaxies are dwarfs.
This script runs the row with each pair on the two SPARC evals that score galaxy by galaxy (into /tmp, never into
results/) and reports the eval's statistic, the median over galaxies of chi2/n, for: Eq. 59 for all, Eq. 60 for all,
and the better of the two for each galaxy.  The last is a bound: no rule for 'dwarf' can do better than choosing, with
hindsight, the pair that fits each galaxy.

    python3 review/audit3b_mog_two_pairs.py
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
EVALS = ["galaxies/sparc-rotation-curves", "galaxies/sparc-outer-from-inner"]
spot = [sys.executable, str(ROOT / "review" / "audit3b_spot.py")]
arguments = ["-t", "mog-stvg"] + [item for eval_id in EVALS for item in ("-e", eval_id)]
subprocess.run(spot + ["--tag", "mogA"] + arguments, check=True, capture_output=True)
subprocess.run(spot + ["--tag", "mogB", "--set", "mog-stvg:M0_msun=2.40e+11", "--set", "mog-stvg:r0_kpc=6.96"] + arguments, check=True, capture_output=True)
for eval_id in EVALS:
    name = eval_id.replace("/", "__") + ".json"
    first = json.loads(Path("/tmp/audit3b-results-mogA/mog-stvg", name).read_text())
    second = json.loads(Path("/tmp/audit3b-results-mogB/mog-stvg", name).read_text())
    a = {row["id"]: row["chi2"] / row["n"] for row in first["score"]["per_case"] if row.get("n")}
    b = {row["id"]: row["chi2"] / row["n"] for row in second["score"]["per_case"] if row.get("n")}
    ids = sorted(set(a) & set(b))
    ra, rb = np.array([a[i] for i in ids]), np.array([b[i] for i in ids])
    print(f"{eval_id}: {len(ids)} galaxies; median chi2/n  Eq. 59 for all {np.median(ra):.2f} ({first['score']['all']['verdict']})"
          f" | Eq. 60 for all {np.median(rb):.2f} ({second['score']['all']['verdict']})"
          f" | the better pair for each galaxy {np.median(np.minimum(ra, rb)):.2f}; Eq. 60 is the better for {int((rb < ra).sum())} galaxies")
print("band of both evals: PASS up to 2.0, TENSION up to 4.0, FAIL above")
