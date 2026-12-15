#!/usr/bin/env python3
"""Build data/btfr.txt for the sparc-btfr eval from the SPARC files in ~/Uploads.  See SOURCES.md.

Run:  python3 evals/galaxies/sparc-btfr/extract.py
Reads  ~/Uploads/16_datasets-cosmology-galaxies/cosmology/sparc/{BTFR_Lelli2019.mrt,SPARC_Lelli2016c.mrt,
       Rotmod_LTG.zip,Bulges.mrt}
Numbers are copied, not converted.
"""
import os
import zipfile
from pathlib import Path

SPARC = Path(os.path.expanduser("~/Uploads/16_datasets-cosmology-galaxies/cosmology/sparc"))
OUT = Path(__file__).resolve().parent / "data"


def data_lines(path):
    lines = path.read_text().splitlines()
    start = max(i for i, line in enumerate(lines) if line.startswith("-----")) + 1
    return [line for line in lines[start:] if line.strip()]


def main():
    order, table = {}, {}
    for i, line in enumerate(data_lines(SPARC / "SPARC_Lelli2016c.mrt")):
        f = line[11:].split()
        order[line[:11].strip()] = i
        table[line[:11].strip()] = {"L": f[6], "MHI": f[12]}
    bulge = dict(line.split() for line in (SPARC / "Bulges.mrt").read_text().splitlines()
                 if line.strip() and not line.startswith("#"))
    OUT.mkdir(exist_ok=True)
    n = 0
    with zipfile.ZipFile(SPARC / "Rotmod_LTG.zip") as z, open(OUT / "btfr.txt", "w") as out:
        out.write("# Baryonic Tully-Fisher data of the SPARC test half (odd 0-based rows of SPARC Table 1) with a\n"
                  "# measured flat velocity.  Made by extract.py; see SOURCES.md.\n"
                  "# name  logMb[Msun]  e_logMb  Vf[km/s]  e_Vf  |  outermost rotation-curve point (M/L = 1):\n"
                  "# Rlast[kpc]  Vgas  Vdisk  Vbul [km/s]  |  L3.6  Lbulge [1e9 Lsun]  MHI [1e9 Msun]\n")
        for line in data_lines(SPARC / "BTFR_Lelli2019.mrt"):
            name, f = line[:12].strip(), line[12:].split()
            log_mb, e_log_mb, vf, e_vf = f[0], f[1], f[4], f[5]
            if float(vf) <= 0.0 or order[name] % 2 == 0:
                continue
            last = [row for row in z.read(name + "_rotmod.dat").decode().splitlines()
                    if row.strip() and not row.startswith("#")][-1].split()
            out.write(" ".join([name, log_mb, e_log_mb, vf, e_vf, last[0], last[3], last[4], last[5],
                                table[name]["L"], bulge[name], table[name]["MHI"]]) + "\n")
            n += 1
    print(n, "galaxies")


if __name__ == "__main__":
    main()
