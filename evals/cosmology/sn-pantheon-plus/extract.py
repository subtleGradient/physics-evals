"""Build data/ for the Pantheon+ eval from the public data release.  Run once:

    python3 evals/cosmology/sn-pantheon-plus/extract.py

Inputs (unchanged copies of the Pantheon+SH0ES DataRelease, 4_DISTANCES_AND_COVAR):
    ~/Uploads/21_cobaya-sn-data-union3-desy5-jla/sn_data/PantheonPlus/Pantheon+SH0ES.dat
    ~/Uploads/21_cobaya-sn-data-union3-desy5-jla/sn_data/PantheonPlus/Pantheon+SH0ES_STAT+SYS.cov
Cut (the standard cosmology selection of Brout et al. 2022 and of the cobaya
'sn.pantheonplus' likelihood): zHD > 0.01, which leaves 1590 of 1701 light curves.
The Cepheid distances (CEPH_DIST, MU_SH0ES) are not used at all; the 10 light
curves at zHD > 0.01 whose hosts have Cepheid distances stay in as ordinary
Hubble-flow supernovae, as in the standard selection.
Outputs:
    data/pantheon_plus.csv       CID, IDSURVEY, zHD, zHEL, m_b_corr, m_b_corr_err_DIAG  (1590 rows)
    data/pantheon_plus_cov.npz   upper triangle (row-major, numpy triu_indices order) of the
                                 1590 x 1590 STAT+SYS covariance of m_b_corr in mag^2, stored as
                                 int32 = round(cov * 1e8).  The release prints 8 decimals, so
                                 this is lossless (the upper triangle is kept where the release
                                 differs from its transpose in the last digit).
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
# The release is symmetric except for 778 entries that differ from their transpose by up to
# 3e-8 mag^2 (last printed digit); we keep the upper triangle.
assert np.max(np.abs(cov - cov.T)) < 5e-8

keep = (table["zHD"] > 0.01).to_numpy()
sub = table.loc[keep, ["CID", "IDSURVEY", "zHD", "zHEL", "m_b_corr", "m_b_corr_err_DIAG"]]
assert len(sub) == 1590
sub.to_csv(OUT / "pantheon_plus.csv", index=False)

c = cov[np.ix_(keep, keep)]
scaled = np.rint(c * 1e8)
assert np.max(np.abs(scaled - c * 1e8)) < 1e-3, "covariance is not on a 1e-8 grid"
iu = np.triu_indices(len(sub))
np.savez_compressed(OUT / "pantheon_plus_cov.npz", n=np.array([len(sub)]), triu_1e8=scaled[iu].astype(np.int32))
print("rows", len(sub), "cond", np.linalg.cond(c))
