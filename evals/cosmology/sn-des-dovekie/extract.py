"""Build data/ for the DES-SN5YR (Dovekie recalibration) eval.  Run once:

    python3 evals/cosmology/sn-des-dovekie/extract.py

Source: ~/Uploads/21_cobaya-sn-data-union3-desy5-jla/sn_data/DES-Dovekie/
    DES-Dovekie_HD.csv      Hubble diagram, 1820 SNe (zHD, zHEL, MU, MUERR, ...)
    covtot_inv_000.npz      INVERSE of the STAT+SYS covariance of MU, upper triangle, float32
(the same two files are in ~/Uploads/18_datasets-cosmology-addendum/cosmology-addendum/
des-sn5yr/dovekie-main as DES-Dovekie_HD.csv with an index column and STAT+SYS.npz).

Outputs:
    data/des_dovekie.csv            zHD, zHEL, MU, MUERR, IDSURVEY (row order unchanged: it is the
                                    order of the covariance)
    data/des_dovekie_covinv.npz     byte-identical copy of covtot_inv_000.npz
"""
import shutil
from pathlib import Path

import numpy as np
import pandas as pd

SRC = Path.home() / "Uploads/21_cobaya-sn-data-union3-desy5-jla/sn_data/DES-Dovekie"
OUT = Path(__file__).resolve().parent / "data"

table = pd.read_csv(SRC / "DES-Dovekie_HD.csv")
pack = np.load(SRC / "covtot_inv_000.npz")
n = int(pack["nsn"][0])
assert n == len(table) == 1820 and pack["cov"].size == n * (n + 1) // 2
table[["zHD", "zHEL", "MU", "MUERR", "IDSURVEY"]].to_csv(OUT / "des_dovekie.csv", index=False)
shutil.copyfile(SRC / "covtot_inv_000.npz", OUT / "des_dovekie_covinv.npz")
print(len(table), table["zHD"].min(), table["zHD"].max(), (table["IDSURVEY"] == 10).sum())
