"""Build data/ for the DESI DR2 BAO eval.  Run once:

    python3 evals/cosmology/bao-desi-dr2/extract.py

Source: ~/Uploads/20_cobaya-bao-data-sdss-eboss-desi/bao_data/desi_bao_dr2/
    desi_gaussian_bao_ALL_GCcomb_mean.txt, desi_gaussian_bao_ALL_GCcomb_cov.txt
(the DESI DR2 release for cobaya; values unchanged, only reformatted).
"""
from pathlib import Path

import numpy as np

SRC = Path.home() / "Uploads/20_cobaya-bao-data-sdss-eboss-desi/bao_data/desi_bao_dr2"
OUT = Path(__file__).resolve().parent / "data"

# Order of the tracers in the ALL_GCcomb file (DESI DR2 results II, arXiv:2503.14738, Table IV).
TRACER = {0.295: "BGS", 0.51: "LRG1", 0.706: "LRG2", 0.934: "LRG3+ELG1", 1.321: "ELG2", 1.484: "QSO", 2.33: "Lya"}

rows = []
for line in (SRC / "desi_gaussian_bao_ALL_GCcomb_mean.txt").read_text().splitlines():
    if line.strip() and not line.startswith("#"):
        z, value, kind = line.split()
        rows.append((TRACER[round(float(z), 3)], float(z), kind.replace("_over_rs", ""), float(value)))
cov = np.loadtxt(SRC / "desi_gaussian_bao_ALL_GCcomb_cov.txt")
assert cov.shape == (len(rows),) * 2 and np.allclose(cov, cov.T)

with open(OUT / "bao_desi_dr2.csv", "w") as f:
    f.write("tracer,z,kind,value,sigma\n")
    for (tracer, z, kind, value), var in zip(rows, np.diag(cov)):
        f.write(f"{tracer},{z:g},{kind},{value:.8f},{np.sqrt(var):.8f}\n")
np.savetxt(OUT / "bao_desi_dr2_cov.txt", cov, fmt="%.8e",
           header="covariance of the 'value' column of bao_desi_dr2.csv, same row order")
print(open(OUT / "bao_desi_dr2.csv").read())
