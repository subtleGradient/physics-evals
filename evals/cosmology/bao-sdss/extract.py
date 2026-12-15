"""Build data/ for the SDSS (MGS + BOSS DR12 + eBOSS DR16) BAO eval.  Run once:

    python3 evals/cosmology/bao-sdss/extract.py

Sources: ~/Uploads/20_cobaya-bao-data-sdss-eboss-desi/bao_data (the files that the eBOSS
collaboration released for CosmoMC/cobaya) and, for the MGS point only, Table III of
Alam et al. 2021 (arXiv:2007.08991), read from the PDF with pdftotext.  See SOURCES.md.
"""
import re
import subprocess
from pathlib import Path

import numpy as np

SRC = Path.home() / "Uploads/20_cobaya-bao-data-sdss-eboss-desi/bao_data"
PDF = Path.home() / "Uploads/35_reference-pdfs-3/2007.08991_eBOSS-DR16-cosmology.pdf"
OUT = Path(__file__).resolve().parent / "data"

rows, blocks = [], []          # (tracer, z, kind, value), list of covariance blocks


def gaussian(tracer, mean_file, cov_file):
    """A released Gaussian measurement: mean vector file + covariance file."""
    start = len(rows)
    for line in (SRC / mean_file).read_text().splitlines():
        if line.strip() and not line.startswith("#"):
            z, value, kind = line.split()
            rows.append((tracer, float(z), kind.replace("_over_rs", ""), float(value)))
    cov = np.atleast_2d(np.loadtxt(SRC / cov_file))
    assert cov.shape == (len(rows) - start,) * 2
    blocks.append(cov)


def grid_moments(tracer, z, grid_file):
    """A released likelihood grid in (D_M/r_d, D_H/r_d): replaced by its mean and covariance."""
    dm, dh, like = np.loadtxt(SRC / grid_file).T
    w = like / like.sum()
    mean = np.array([np.sum(w * dm), np.sum(w * dh)])
    d = np.vstack([dm - mean[0], dh - mean[1]])
    cov = (d * w) @ d.T
    rows.append((tracer, z, "DM", mean[0]))
    rows.append((tracer, z, "DH", mean[1]))
    blocks.append(cov)


# MGS (Ross et al. 2015): D_V/r_d = 4.47 +- 0.17 at z_eff = 0.15, from Table III of Alam et al. 2021.
text = subprocess.run(["pdftotext", "-layout", str(PDF), "-"], capture_output=True, text=True).stdout
line = next(l for l in text.splitlines() if l.startswith("DV (z)/rd") and "18.33" in l)
value, error = map(float, re.search(r"DV \(z\)/rd\s+([0-9.]+) ± ([0-9.]+)", line).groups())
assert (value, error) == (4.47, 0.17)
rows.append(("MGS", 0.15, "DV", value))
blocks.append(np.array([[error ** 2]]))

gaussian("BOSS-DR12-LRG", "sdss_DR12_LRG_BAO_DMDH.dat", "sdss_DR12_LRG_BAO_DMDH_covtot.txt")
gaussian("eBOSS-DR16-LRG", "sdss_DR16_LRG_BAO_DMDH.dat", "sdss_DR16_LRG_BAO_DMDH_covtot.txt")
gaussian("eBOSS-DR16-QSO", "sdss_DR16_QSO_BAO_DMDH.txt", "sdss_DR16_QSO_BAO_DMDH_covtot.txt")
grid_moments("eBOSS-DR16-LyaAuto", 2.334, "sdss_DR16_LYAUTO_BAO_DMDHgrid.txt")
grid_moments("eBOSS-DR16-LyaxQSO", 2.334, "sdss_DR16_LYxQSO_BAO_DMDHgrid.txt")

n = len(rows)
cov = np.zeros((n, n))
at = 0
for block in blocks:
    k = len(block)
    cov[at:at + k, at:at + k] = block
    at += k
assert at == n

with open(OUT / "bao_sdss.csv", "w") as f:
    f.write("tracer,z,kind,value,sigma\n")
    for (tracer, z, kind, value), var in zip(rows, np.diag(cov)):
        f.write(f"{tracer},{z:g},{kind},{value:.6f},{np.sqrt(var):.6f}\n")
np.savetxt(OUT / "bao_sdss_cov.txt", cov, fmt="%.8e",
           header="covariance of the 'value' column of bao_sdss.csv, same row order")
print(open(OUT / "bao_sdss.csv").read())
