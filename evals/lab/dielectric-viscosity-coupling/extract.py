#!/usr/bin/env python3
"""Extract the dielectric-peak / viscosity data from the Roskilde 'Glass and Time' archives.

Usage:  python3 extract.py      (run inside evals/lab/dielectric-viscosity-coupling/)
Reads   ~/Uploads/15_datasets-extra-hepdata-glass-cavitation/data3/glass-roskilde/
            roskilde_J_Chem_Phys_136_081102.zip   <liquid>/<liquid>_epsilon.dat: T, log10(f_peak/Hz) of the dielectric loss
            roskilde_J_Chem_Phys_138_12A543.zip   <liquid>/shearViscosity.dat:   T, log10(eta/Pa s) by three methods
Writes  data/coupling.tsv

Nothing is typed in; the procedure below was fixed before any theory was scored.
  * A temperature is used when the dielectric file and the viscosity file both list it.
  * Viscosity: mean of log10(eta) over the methods available at that temperature.
    Uncertainty: half the range over those methods, but not less than the rms of such half-ranges
    over the temperatures of that liquid where at least two methods exist.
  * Loss-peak frequency uncertainty: the files give none.  It is estimated from the smoothness of
    log10 f_peak(T): each point is predicted by a parabola through its four nearest neighbours in
    the full dielectric file, and the rms of the prediction errors (over the liquid) is used.
  * Reference state of each liquid: the used temperature closest to the middle of the used range.
"""
import io
import os
import zipfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = Path(os.path.expanduser("~/Uploads/15_datasets-extra-hepdata-glass-cavitation/data3/glass-roskilde"))
LIQUIDS = [  # label, path of the dielectric file, path of the viscosity file
    ("DC704", "J_Chem_Phys_136_081102_data/DC704/dc704_epsilon.dat", "J_Chem_Phys_138_12A543_data/DC704/shearViscosity.dat"),
    ("5PPE", "J_Chem_Phys_136_081102_data/5PPE/5PPE_epsilon.dat", "J_Chem_Phys_138_12A543_data/PPE/shearViscosity.dat"),
]


def table(zname, member):
    with zipfile.ZipFile(ROOT / zname) as z:
        return np.genfromtxt(io.BytesIO(z.read(member)), comments="#")


def smoothness(T, y):
    order = np.argsort(T)
    T, y = T[order], y[order]
    errors = []
    for i in range(len(T)):
        near = np.argsort(np.abs(T - T[i]))[1:5]
        errors.append(y[i] - np.polyval(np.polyfit(T[near], y[near], 2), T[i]))
    return float(np.sqrt(np.mean(np.square(errors))))


def main():
    lines = []
    for label, diel, visc in LIQUIDS:
        e = table("roskilde_J_Chem_Phys_136_081102.zip", diel)
        v = table("roskilde_J_Chem_Phys_138_12A543.zip", visc)
        sigma_f = smoothness(e[:, 0], e[:, 1])
        rows = []
        for T, log_f in e[:, :2]:
            match = v[v[:, 0] == T]
            if len(match) == 0:
                continue
            methods = match[0, 1:]
            have = methods[np.isfinite(methods)]
            rows.append([T, log_f, float(np.mean(have)), float(have.max() - have.min()) / 2.0, len(have), *methods])
        rows = np.array(sorted(rows))
        multi = rows[rows[:, 4] >= 2]
        floor = float(np.sqrt(np.mean(multi[:, 3] ** 2)))
        mid = 0.5 * (rows[0, 0] + rows[-1, 0])
        ref = int(np.argmin(np.abs(rows[:, 0] - mid)))
        for i, r in enumerate(rows):
            lines.append("%s\t%.2f\t%.6f\t%.4f\t%.6f\t%.4f\t%d\t%d\t%.6f\t%.6f\t%.6f" % (
                label, r[0], r[1], sigma_f, r[2], max(r[3], floor), int(r[4]), int(i == ref), r[5], r[6], r[7]))
        print(label, "points", len(rows), "sigma_log_f", round(sigma_f, 4), "eta floor", round(floor, 4), "reference T", rows[ref, 0])
    with open(HERE / "data" / "coupling.tsv", "w") as out:
        out.write("# Dielectric loss-peak frequency and steady shear viscosity of two supercooled liquids; see extract.py and SOURCES.md\n")
        out.write("# log10_f_peak: J_Chem_Phys_136_081102 <liquid>_epsilon.dat col 2.  log10_eta_*: J_Chem_Phys_138_12A543 shearViscosity.dat cols 2-4.\n")
        out.write("liquid\tT_K\tlog10_f_peak_Hz\tsigma_log10_f\tlog10_eta_Pa_s\tsigma_log10_eta\tn_methods\tis_reference\tlog10_eta_TTS\tlog10_eta_dc\tlog10_eta_helmholtz\n")
        out.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
