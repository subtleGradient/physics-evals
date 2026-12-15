#!/usr/bin/env python3
"""Build data/ for the sparc-rar eval from the SPARC files in ~/Uploads.  See SOURCES.md.

Run:  python3 evals/galaxies/sparc-rar/extract.py
Reads  ~/Uploads/16_datasets-cosmology-galaxies/cosmology/sparc/{SPARC_Lelli2016c.mrt,Rotmod_LTG.zip,RARbins.mrt}
Writes data/points.txt (the g_bar of every train-half point and its bin), data/bins.txt, data/cov.txt.
Deterministic (fixed bootstrap seed).
"""
import io
import os
import zipfile
from pathlib import Path

import numpy as np
from astropy import units as u

SPARC = Path(os.path.expanduser("~/Uploads/16_datasets-cosmology-galaxies/cosmology/sparc"))
OUT = Path(__file__).resolve().parent / "data"
KPC = u.kpc.to(u.m)
UPS_DISK, UPS_BULGE = 0.5, 0.7           # SPARC population-synthesis values at 3.6 micron (Lelli+2016 Sect. 5.1, Eq. 7)
SYS_DEX = 0.1                            # size of the stellar-mass shift whose effect is reported (not used in cov)
EDGES = np.linspace(-11.8, -8.8, 15)     # 14 bins in log10 g_bar; reproduces the published RARbins.mrt (checked below)
MIN_GALAXIES = 5                         # a bin must be populated by at least this many galaxies
N_BOOT, SEED = 4000, 20261215


def table1():
    lines = (SPARC / "SPARC_Lelli2016c.mrt").read_text().splitlines()
    start = max(i for i, line in enumerate(lines) if line.startswith("-----")) + 1
    rows = []
    for line in lines[start:]:
        if line.strip():
            f = line[11:].split()
            rows.append({"name": line[:11].strip(), "inc": float(f[4]), "Q": int(f[16])})
    return rows


def rotmod():
    out = {}
    with zipfile.ZipFile(SPARC / "Rotmod_LTG.zip") as z:
        for name in z.namelist():
            if name.endswith("_rotmod.dat"):
                out[name[:-len("_rotmod.dat")]] = np.loadtxt(io.StringIO(z.read(name).decode()), ndmin=2)
    return out


def points(a, shift_dex=0.0):
    """log10 g_bar and log10 g_obs (m/s^2) of the points of one galaxy that survive the cuts."""
    R, V, eV, Vgas, Vdisk, Vbul = a[:, :6].T
    scale = 10.0 ** shift_dex
    v2 = lambda s: (Vgas * np.abs(Vgas) + s * UPS_DISK * Vdisk * np.abs(Vdisk) + s * UPS_BULGE * Vbul * np.abs(Vbul))
    keep = (eV / V < 0.1) & (v2(1.0) > 0)            # cuts are made at the fiducial mass-to-light ratios
    gbar = v2(scale)[keep] * 1.0e6 / (R[keep] * KPC)
    gobs = V[keep] ** 2 * 1.0e6 / (R[keep] * KPC)
    return np.log10(gbar), np.log10(gobs)


def binned(xs, ys):
    x, y = np.concatenate(xs), np.concatenate(ys)
    which = np.digitize(x, EDGES) - 1
    X, Y, N = np.full(14, np.nan), np.full(14, np.nan), np.zeros(14, int)
    for b in range(14):
        m = which == b
        N[b] = m.sum()
        if N[b]:
            X[b], Y[b] = x[m].mean(), y[m].mean()
    return X, Y, N


def main():
    table, curves = table1(), rotmod()
    selected = [(i, row) for i, row in enumerate(table) if row["Q"] < 3 and row["inc"] >= 30.0]
    assert len(selected) == 153

    # 1. check: all 153 galaxies reproduce the published binned relation (Lelli+2017, RARbins.mrt)
    pts = [points(curves[row["name"]]) for _, row in selected]
    X, Y, N = binned([p[0] for p in pts], [p[1] for p in pts])
    published = np.array([line.split() for line in (SPARC / "RARbins.mrt").read_text().splitlines()
                          if line.strip().startswith("-") and not line.startswith("---")], dtype=float)
    assert published.shape == (14, 4)
    print("all 153 galaxies:", sum(len(p[0]) for p in pts), "points;", int(N.sum()), "inside the bins; RARbins.mrt has",
          int(published[:, 3].sum()))
    print("max |dx|, |dy|, |dN| against RARbins.mrt:", np.abs(X - published[:, 0]).max().round(3),
          np.abs(Y - published[:, 1]).max().round(3), np.abs(N - published[:, 3]).max())
    assert np.abs(X - published[:, 0]).max() < 0.03 and np.abs(Y - published[:, 1]).max() < 0.015

    # 2. the train half: galaxies at even (0-based) rows of SPARC Table 1
    train = [row["name"] for i, row in selected if i % 2 == 0]
    pts = [points(curves[name]) for name in train]
    X, Y, N = binned([p[0] for p in pts], [p[1] for p in pts])
    n_gal = np.array([sum(1 for p in pts if np.any((np.digitize(p[0], EDGES) - 1) == b)) for b in range(14)])
    use = n_gal >= MIN_GALAXIES
    print("train galaxies:", len(train), "points:", int(N[use].sum()), "bins used:", int(use.sum()))

    # 3. covariance of the bin means: bootstrap over galaxies (points within a galaxy share its distance,
    #    inclination and mass-to-light ratio, so galaxies, not points, are the independent units)
    rng = np.random.default_rng(SEED)
    draws = []
    while len(draws) < N_BOOT:
        pick = rng.integers(0, len(train), len(train))
        _, yb, _ = binned([pts[i][0] for i in pick], [pts[i][1] for i in pick])
        if np.all(np.isfinite(yb[use])):
            draws.append(yb[use])
    cov_boot = np.cov(np.array(draws).T)
    k = int(use.sum())
    hartlap = (len(train) - 1) / (len(train) - k - 2)      # unbiased inverse of a covariance estimated from n galaxies
    # 4. common-mode systematic: all stellar masses scaled by 10^SYS_DEX.  Every point keeps its g_obs and
    #    moves in log g_bar by an amount that depends on its gas fraction; at fixed g_bar the bin mean
    #    therefore moves by -(local slope of the relation) x (mean shift of the bin's points).
    x_all = np.concatenate([p[0] for p in pts])
    x_up = np.concatenate([points(curves[name], +SYS_DEX)[0] for name in train])
    x_dn = np.concatenate([points(curves[name], -SYS_DEX)[0] for name in train])
    which = np.digitize(x_all, EDGES) - 1
    shift = np.array([0.5 * (x_up[which == b] - x_dn[which == b]).mean() for b in np.flatnonzero(use)])
    err = np.sqrt(np.diag(cov_boot))
    slope = np.polyval(np.polyder(np.polyfit(X[use], Y[use], 2, w=1.0 / err)), X[use])   # empirical, no theory
    direction = -slope * shift
    cov = hartlap * cov_boot          # the common-mode direction is reported in bins.txt but NOT added (see SOURCES.md)

    OUT.mkdir(exist_ok=True)
    with open(OUT / "points.txt", "w") as f:
        f.write("# SPARC train half: log10 of the Newtonian baryonic acceleration g_bar [m/s^2] of every point used,\n"
                "# and the index of its bin (row of bins.txt).  Made by extract.py; see SOURCES.md.\n")
        index = np.cumsum(use) - 1
        for name, (x, _) in zip(train, pts):
            for xi in x:
                b = np.digitize(xi, EDGES) - 1
                if 0 <= b < 14 and use[b]:
                    f.write(f"{xi:.5f} {index[b]:d}\n")
    with open(OUT / "bins.txt", "w") as f:
        f.write("# SPARC train half, binned radial acceleration relation.  Made by extract.py; see SOURCES.md.\n"
                "# mean_log10_gbar  mean_log10_gobs  [m/s^2]  n_points  n_galaxies  err_bootstrap  shift_if_stellar_masses_+0.1dex\n")
        for j, b in enumerate(np.flatnonzero(use)):
            f.write(f"{X[b]:.4f} {Y[b]:.4f} {N[b]:d} {n_gal[b]:d} {np.sqrt(hartlap * cov_boot[j, j]):.4f} {direction[j]:+.4f}\n")
    np.savetxt(OUT / "cov.txt", cov, fmt="%.6e",
               header="covariance of mean_log10_gobs between the bins of bins.txt [dex^2]:\n"
                      f"{hartlap:.4f} x galaxy bootstrap ({N_BOOT} resamples, seed {SEED})")
    try:
        print("train galaxies:", " ".join(train))
    except BrokenPipeError:
        pass


if __name__ == "__main__":
    main()
