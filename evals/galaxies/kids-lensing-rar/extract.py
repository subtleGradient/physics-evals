#!/usr/bin/env python3
"""Build data/ for the kids-lensing-rar eval from the Brouwer et al. (2021) release in ~/Uploads.  See SOURCES.md.

Run:  python3 evals/galaxies/kids-lensing-rar/extract.py
Reads  ~/Uploads/32_kids-lensing-rar-brouwer2021/brouwer2021_rar.tar, members
       Fig-4-5-C1_RAR-KiDS-isolated_Nobins.txt and Fig-4-5-C1_RAR-KiDS-isolated_covmatrix.txt
Applies the multiplicative shear-calibration correction as the release README prescribes
(ESD / bias, covariance / bias) and keeps the bins with g_bar > 1.0e-13 m/s^2.
"""
import io
import os
import tarfile
from pathlib import Path

import numpy as np

TAR = Path(os.path.expanduser("~/Uploads/32_kids-lensing-rar-brouwer2021/brouwer2021_rar.tar"))
STEM = "Fig-4-5-C1_RAR-KiDS-isolated"
G_BAR_MIN = 1.0e-13          # m/s^2; below this the photometric isolation criterion is unreliable (Brouwer+2021 Sect. 5.2)
OUT = Path(__file__).resolve().parent / "data"


def main():
    with tarfile.open(TAR) as tar:
        profile = np.loadtxt(io.BytesIO(tar.extractfile(STEM + "_Nobins.txt").read()))
        covfile = np.loadtxt(io.BytesIO(tar.extractfile(STEM + "_covmatrix.txt").read()))
    g_bar, esd, esd_x, err, bias = profile[:, 0], profile[:, 1], profile[:, 2], profile[:, 3], profile[:, 4]
    n = g_bar.size
    assert covfile.shape == (n * n, 7)
    assert np.allclose(covfile[:, 2].reshape(n, n)[:, 0], g_bar, rtol=1e-4)
    cov = (covfile[:, 4] / covfile[:, 6]).reshape(n, n)
    esd, esd_x, err = esd / bias, esd_x / bias, err / bias
    assert np.allclose(np.sqrt(np.diag(cov)), err, rtol=2e-3), "diagonal of the covariance must equal the quoted errors"
    keep = g_bar > G_BAR_MIN
    OUT.mkdir(exist_ok=True)
    np.savetxt(OUT / "esd.txt", np.column_stack([g_bar, esd, err, esd_x])[keep], fmt="%.5e",
               header="kids-lensing-rar: stacked excess surface density of isolated lens galaxies in bins of g_bar\n"
                      "(calibration-corrected).  Made by extract.py; see SOURCES.md.\n"
                      "g_bar[h70 m/s^2]  ESD_t[h70 Msun/pc^2]  error  ESD_x")
    np.savetxt(OUT / "cov.txt", cov[np.ix_(keep, keep)], fmt="%.6e",
               header="covariance of ESD_t between the bins of esd.txt [(h70 Msun/pc^2)^2], calibration-corrected")
    print(int(keep.sum()), "of", n, "bins kept")


if __name__ == "__main__":
    main()
