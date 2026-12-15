#!/usr/bin/env python3
"""Build data/ for the sparc-rotation-curves eval from the SPARC files in ~/Uploads.  See SOURCES.md.

Run:  python3 evals/galaxies/sparc-rotation-curves/extract.py
Reads  ~/Uploads/16_datasets-cosmology-galaxies/cosmology/sparc/{SPARC_Lelli2016c.mrt,Rotmod_LTG.zip,Bulges.mrt}
Writes data/galaxies.txt and data/curves.txt: numbers copied, not converted (kpc, km/s, 1e9 L_sun, Mpc, deg).
"""
import io
import os
import zipfile
from pathlib import Path

import numpy as np

SPARC = Path(os.path.expanduser("~/Uploads/16_datasets-cosmology-galaxies/cosmology/sparc"))
OUT = Path(__file__).resolve().parent / "data"
UPS_DISK, UPS_BULGE = 0.5, 0.7      # only used for the cut "Newtonian baryonic acceleration is positive"
MIN_POINTS = 5                      # a galaxy needs this many surviving points to be scored


def table1():
    lines = (SPARC / "SPARC_Lelli2016c.mrt").read_text().splitlines()
    start = max(i for i, line in enumerate(lines) if line.startswith("-----")) + 1
    rows = []
    for line in lines[start:]:
        if line.strip():
            f = line[11:].split()
            rows.append({"name": line[:11].strip(), "D": f[1], "e_D": f[2], "f_D": f[3], "inc": f[4], "e_inc": f[5],
                         "L": f[6], "MHI": f[12], "Q": int(f[16])})
    return rows


def main():
    table = table1()
    bulge = {}
    for line in (SPARC / "Bulges.mrt").read_text().splitlines():
        if line.strip() and not line.startswith("#"):
            name, value = line.split()
            bulge[name] = value
    selected = [(i, row) for i, row in enumerate(table) if row["Q"] < 3 and float(row["inc"]) >= 30.0]
    assert len(selected) == 153
    test = [row for i, row in selected if i % 2 == 1]          # odd (0-based) rows of SPARC Table 1
    OUT.mkdir(exist_ok=True)
    n_points = n_galaxies = 0
    with zipfile.ZipFile(SPARC / "Rotmod_LTG.zip") as z, open(OUT / "galaxies.txt", "w") as fg, \
            open(OUT / "curves.txt", "w") as fc:
        fg.write("# SPARC test half (odd 0-based rows of Table 1 with Q < 3 and Inc >= 30 deg).  Made by extract.py.\n"
                 "# name  D[Mpc]  e_D[Mpc]  f_D  Inc[deg]  e_Inc[deg]  L3.6[1e9 Lsun]  Lbulge[1e9 Lsun]  MHI[1e9 Msun]  Q\n")
        fc.write("# Rotation-curve points of the galaxies in galaxies.txt with errV/Vobs < 0.1 and positive Newtonian\n"
                 "# baryonic acceleration at M/L = 0.5 (disc), 0.7 (bulge).  Columns as in SPARC Rotmod_LTG (M/L = 1):\n"
                 "# name  Rad[kpc]  Vobs[km/s]  errV[km/s]  Vgas[km/s]  Vdisk[km/s]  Vbul[km/s]\n")
        for row in test:
            lines = [line for line in z.read(row["name"] + "_rotmod.dat").decode().splitlines()
                     if line.strip() and not line.startswith("#")]
            kept = []
            for line in lines:
                f = line.split()
                R, V, eV, Vg, Vd, Vb = (float(x) for x in f[:6])
                v2 = Vg * abs(Vg) + UPS_DISK * Vd * abs(Vd) + UPS_BULGE * Vb * abs(Vb)
                if eV / V < 0.1 and v2 > 0:
                    kept.append(" ".join([row["name"]] + f[:6]) + "\n")
            if len(kept) < MIN_POINTS:
                print("dropped (fewer than", MIN_POINTS, "points after cuts):", row["name"], len(kept))
                continue
            fc.writelines(kept)
            n_galaxies += 1
            n_points += len(kept)
            fg.write(" ".join([row["name"], row["D"], row["e_D"], row["f_D"], row["inc"], row["e_inc"], row["L"],
                               bulge[row["name"]], row["MHI"], str(row["Q"])]) + "\n")
    print(n_galaxies, "galaxies,", n_points, "points")


if __name__ == "__main__":
    main()
