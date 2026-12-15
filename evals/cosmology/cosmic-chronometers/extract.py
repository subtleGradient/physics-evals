"""Build data/ for the cosmic-chronometer eval.  Run once:

    python3 evals/cosmology/cosmic-chronometers/extract.py

Source: ~/Uploads/22_cosmic-chronometers-covariance/CCcovariance (M. Moresco's public
repository 'CCcovariance'):
    data/HzTable_MM_BC03.dat   15 H(z) measurements (Moresco et al. 2012, Moresco 2015,
                               Moresco et al. 2016), BC03 stellar population models
    data/data_MM20.dat         systematic error budget of Moresco et al. 2020 (percent of H)
The covariance is built exactly as in examples/CC_covariance.ipynb of that repository:

    Cov = diag(errHz^2) + Cov_IMF + Cov_SPS(odd one out),
    Cov_X[i, j] = H_i x_i H_j x_j,   x = np.interp(z, zmod, column)/100.

Outputs: data/cc_hz.csv (z, H, errHz in km/s/Mpc, reference) and data/cc_cov.txt ((km/s/Mpc)^2).
"""
from pathlib import Path

import numpy as np

SRC = Path.home() / "Uploads/22_cosmic-chronometers-covariance/CCcovariance/data"
OUT = Path(__file__).resolve().parent / "data"

z, Hz, errHz = np.genfromtxt(SRC / "HzTable_MM_BC03.dat", comments="#", usecols=(0, 1, 2), unpack=True, delimiter=",")
ref = np.genfromtxt(SRC / "HzTable_MM_BC03.dat", comments="#", usecols=(5,), unpack=True, dtype=str, delimiter=",")
zmod, imf, slib, sps, spsooo = np.genfromtxt(SRC / "data_MM20.dat", comments="#", usecols=(0, 1, 2, 3, 4), unpack=True)

imf_intp = np.interp(z, zmod, imf) / 100
spsooo_intp = np.interp(z, zmod, spsooo) / 100
cov = np.diag(errHz ** 2) + np.outer(Hz * imf_intp, Hz * imf_intp) + np.outer(Hz * spsooo_intp, Hz * spsooo_intp)

with open(OUT / "cc_hz.csv", "w") as f:
    f.write("z,H_km_s_Mpc,errH_km_s_Mpc,reference\n")
    for row in zip(z, Hz, errHz, ref):
        f.write("{:.10g},{:.10g},{:.10g},{}\n".format(*row))
np.savetxt(OUT / "cc_cov.txt", cov, fmt="%.8e",
           header="covariance of H in (km/s/Mpc)^2, rows as in cc_hz.csv: diag(errH^2) + IMF + SPS(odd one out)")
print(open(OUT / "cc_hz.csv").read(), np.sqrt(np.diag(cov)))
