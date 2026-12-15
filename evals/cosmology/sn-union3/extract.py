"""Build data/ for the Union3 eval.  Run once:

    python3 evals/cosmology/sn-union3/extract.py

Source: ~/Uploads/21_cobaya-sn-data-union3-desy5-jla/sn_data/Union3/
    lcparam_full.txt    22 spline nodes of the Union3/UNITY1.5 distance-modulus curve (zcmb, zhel, mb)
    mag_covmat.txt      their 22 x 22 covariance in mag^2 (first line: 22)
Values unchanged, only reformatted.
"""
from pathlib import Path

import numpy as np

SRC = Path.home() / "Uploads/21_cobaya-sn-data-union3-desy5-jla/sn_data/Union3"
OUT = Path(__file__).resolve().parent / "data"

rows = [line.split() for line in (SRC / "lcparam_full.txt").read_text().splitlines() if not line.startswith("#")]
raw = np.loadtxt(SRC / "mag_covmat.txt")
n = int(raw[0])
assert n == len(rows) == 22
cov = raw[1:].reshape(n, n)
assert np.allclose(cov, cov.T, rtol=1e-10)
with open(OUT / "union3.csv", "w") as f:
    f.write("node,zcmb,zhel,mb,sigma\n")
    for row, var in zip(rows, np.diag(cov)):
        f.write(f"{row[0]},{row[1]},{row[2]},{row[4]},{np.sqrt(var):.6f}\n")
np.savetxt(OUT / "union3_cov.txt", cov, fmt="%.16e", header="covariance of mb in mag^2, rows as in union3.csv")
print(open(OUT / "union3.csv").read())
