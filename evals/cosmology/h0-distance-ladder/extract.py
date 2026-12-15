"""Build data/ for the distance-ladder H0 eval from the Pantheon+SH0ES data release.  Run once:

    python3 evals/cosmology/h0-distance-ladder/extract.py

Inputs:
    ~/Uploads/21_cobaya-sn-data-union3-desy5-jla/sn_data/PantheonPlus/Pantheon+SH0ES.dat
    ~/Uploads/21_cobaya-sn-data-union3-desy5-jla/sn_data/PantheonPlus/Pantheon+SH0ES_STAT+SYS.cov
Rows kept:
    role = cal   IS_CALIBRATOR == 1: 77 light curves of supernovae in hosts with a Cepheid distance
                 modulus CEPH_DIST (SH0ES, Riess et al. 2022)
    role = hf    USED_IN_SH0ES_HF == 1: the 277 Hubble-flow light curves (0.023 < z < 0.15) that
                 SH0ES used to measure H0
Outputs:
    data/ladder.csv        role, CID, zHD, zHEL, m_b_corr, CEPH_DIST   (354 rows, release order)
    data/ladder_cov.npz    upper triangle of the 354 x 354 STAT+SYS block, int32 = round(cov * 1e8)
                           (lossless: the release prints 8 decimals).  For calibrator rows the
                           release covariance is that of m_b_corr - CEPH_DIST (it includes the
                           Cepheid distance covariance).
"""
from pathlib import Path

import numpy as np
import pandas as pd

SRC = Path.home() / "Uploads/21_cobaya-sn-data-union3-desy5-jla/sn_data/PantheonPlus"
OUT = Path(__file__).resolve().parent / "data"

table = pd.read_csv(SRC / "Pantheon+SH0ES.dat", sep=r"\s+")
raw = np.loadtxt(SRC / "Pantheon+SH0ES_STAT+SYS.cov")
n = int(raw[0])
assert n == len(table) == 1701
cov = raw[1:].reshape(n, n)

cal = (table["IS_CALIBRATOR"] == 1).to_numpy()
hf = (table["USED_IN_SH0ES_HF"] == 1).to_numpy()
assert cal.sum() == 77 and hf.sum() == 277 and not np.any(cal & hf)
keep = cal | hf
sub = table.loc[keep, ["CID", "zHD", "zHEL", "m_b_corr", "CEPH_DIST"]].copy()
sub.insert(0, "role", np.where(cal[keep], "cal", "hf"))
assert np.all(sub.loc[sub["role"] == "cal", "CEPH_DIST"] > 0)
sub.to_csv(OUT / "ladder.csv", index=False)

c = cov[np.ix_(keep, keep)]
scaled = np.rint(c * 1e8)
assert np.max(np.abs(scaled - c * 1e8)) < 1e-3
np.savez_compressed(OUT / "ladder_cov.npz", n=np.array([len(sub)]),
                    triu_1e8=scaled[np.triu_indices(len(sub))].astype(np.int32))
hfz = sub.loc[sub["role"] == "hf", "zHD"]
print(len(sub), "hf z range", hfz.min(), hfz.max(), "hosts", sub.loc[sub["role"] == "cal", "CEPH_DIST"].nunique())
