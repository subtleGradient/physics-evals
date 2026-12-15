#!/usr/bin/env python3
"""How much of status-quo's FAIL on the galaxy evals is the halo recipe?

theories/status-quo/modules/galaxies.py predicts each halo from the stellar mass with the Genzel et al. 2020
Eq. A13 relation (a fit its authors recommend for z > 0.5, used here at z = 0 and 0.25) and one concentration,
10.9 (1+z)^-0.83, for every mass.  This script leaves the code alone and moves two declared numbers over
ranges a LambdaCDM practitioner would call ordinary: the concentration at z = 0 (simulated halos of 1e12 to
1e13 Msun have c200 of about 8 to 6) and the normalisation of the halo mass (the scatter and the systematic
spread of published stellar-to-halo relations is 0.2 to 0.3 dex; late-type and isolated galaxies sit in
lighter halos than the all-galaxy relation gives).  Nothing is fitted.

    python3 review/status_quo_halo_sensitivity.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from review.direct import Direct

t = Direct("status-quo")
base_norm = t.parameters["smhm_norm"]
EVALS = ["galaxies/kids-lensing-rar", "galaxies/sparc-btfr", "galaxies/sparc-rotation-curves"]
print(f"{'conc_z0':>8s} {'halo mass shift (dex)':>22s}   " + "   ".join(f"{e.split('/')[1]:>26s}" for e in EVALS))
for conc in (10.9, 9.0, 7.0, 5.0):
    for shift in (0.0, -0.15, -0.3):
        cells = []
        for e in EVALS:
            s = t.score(e, conc_z0=conc, smhm_norm=base_norm + shift)["all"]
            stat = s["median_case_chi2_per_n"] if "rotation" in e else s["chi2_per_dof"]
            cells.append(f"{s['verdict']:>8s} {stat:6.2f} ({s['sigma']:6.1f} sigma)")
        print(f"{conc:8.1f} {shift:22.2f}   " + "   ".join(cells))
