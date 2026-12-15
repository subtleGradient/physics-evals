#!/usr/bin/env python3
"""Extract the atomic-spectra data used by evals/atomic/* from the files in ~/Uploads.

Run from anywhere:  python3 evals/atomic/_tools/extract.py
It rewrites the data/ directories of the atomic evals.  Nothing is typed by hand: every number
written comes from one of the source files named below (see each eval's SOURCES.md).

Sources
  ASD    ~/Uploads/28_nist-asd-atomic-levels-ionization   NIST Atomic Spectra Database 5.12 exports
  CODATA ~/Uploads/05_particle-physics-datasets/data/constants/codata_allascii.txt   CODATA 2022
  IAEA   ~/Uploads/29_iaea-livechart-levels-gammas-radii/ground_states_all_nuclides_incl_charge_radii.csv
"""
import csv
import os
import re
from pathlib import Path

UP = Path(os.path.expanduser("~/Uploads"))
ASD = UP / "28_nist-asd-atomic-levels-ionization"
CODATA = UP / "05_particle-physics-datasets/data/constants/codata_allascii.txt"
IAEA = UP / "29_iaea-livechart-levels-gammas-radii/ground_states_all_nuclides_incl_charge_radii.csv"
OUT = Path(__file__).resolve().parent.parent

FLAG = {("", ""): "measured", ("[", "]"): "interpolated", ("(", ")"): "calculated"}
LETTER = "SPDFGHIKLMNOQ"
ORBITAL = "spdfghiklmnoq"


def asd_rows(path):
    with open(path, newline="") as handle:
        rows = [[re.sub(r'^="(.*)"$', r"\1", cell).strip() for cell in row] for row in csv.reader(handle)]
    head = rows[0]
    return [dict(zip(head, row)) for row in rows[1:] if len(row) >= len(head) - 1]


def codata():
    out = {}
    for line in open(CODATA):
        parts = re.split(r"\s{2,}", line.rstrip())
        if len(parts) >= 3 and re.match(r"^-?[\d.]", parts[1]):
            value = parts[1].replace(" ", "").replace("...", "")
            unc = parts[2].replace(" ", "")
            out[parts[0]] = (float(value), 0.0 if "exact" in unc else float(unc), value)
    return out


def write(path, header, rows, comment):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as handle:
        for line in comment:
            handle.write("# " + line + "\n")
        handle.write(",".join(header) + "\n")
        for row in rows:
            handle.write(",".join(str(v) for v in row) + "\n")
    print("wrote", path.relative_to(OUT.parent.parent), len(rows), "rows")


# ---------------------------------------------------------------- nuclei
def nuclei():
    """Bare nuclear masses [kg] and rms charge radii [m] of 1H, 4He, 7Li, 9Be, 11B, 12C."""
    c = codata()
    m_u, m_e_u, ev_u = c["atomic mass constant"][0], c["electron mass in u"][0], c["electron volt-atomic mass unit relationship"][0]
    binding = {int(r["At. num"]): r for r in asd_rows(ASD / "ionization/H-C_total_binding_energies_eV.csv")
               if r["Ion Charge"] == "0"}
    iaea = {}
    with open(IAEA, newline="") as handle:
        for r in csv.DictReader(handle):
            iaea[(int(r["z"]), int(r["n"]))] = r
    rows = []
    for z, a, sym in [(1, 1, "H"), (2, 4, "He"), (3, 7, "Li"), (4, 9, "Be"), (5, 11, "B"), (6, 12, "C")]:
        g = iaea[(z, a - z)]
        if z == 1:
            mass, mass_src = c["proton mass"][0], "CODATA2022 'proton mass'"
            radius, radius_src = c["proton rms charge radius"][0], "CODATA2022 'proton rms charge radius'"
        else:
            if z == 2:
                mass, mass_src = c["alpha particle mass"][0], "CODATA2022 'alpha particle mass'"
            else:
                b_ev = float(binding[z]["Binding Energy (a) (eV)"])
                mass = (float(g["atomic_mass"]) * 1e-6 - z * m_e_u + b_ev * ev_u) * m_u
                mass_src = "IAEA atomic_mass - Z m_e + ASD total electron binding energy"
            radius, radius_src = float(g["radius"]) * 1e-15, "IAEA radius (fm)"
        rows.append((z, a, sym, f"{mass:.11e}", f"{radius:.5e}", mass_src, radius_src))
    return rows


NUCLEI_HEAD = ["Z", "A", "symbol", "m_nucleus_kg", "r_charge_m", "mass_source", "radius_source"]
NUCLEI_NOTE = ["bare nuclear mass and rms charge radius; written by evals/atomic/_tools/extract.py"]


# ---------------------------------------------------------------- hydrogen
def hydrogen_levels():
    rows = []
    for r in asd_rows(ASD / "levels/H_I_levels_cm-1.csv"):
        conf, term, jj = r["Configuration"], r["Term"], r["J"]
        m = re.fullmatch(r"(\d+)([a-z])", conf)
        if not m or not term or "/" not in jj:
            continue                      # centroids of a whole shell ('2', '3', ...) and the limit
        n, l = int(m.group(1)), ORBITAL.index(m.group(2))
        num, den = jj.split("/")
        rows.append((n, l, float(num) / float(den), r["Level (cm-1)"], r["Uncertainty (cm-1)"],
                     FLAG[(r["Prefix"], r["Suffix"])]))
    return rows


H_HEAD = ["n", "l", "j", "level_cm-1", "unc_cm-1", "asd_flag"]
H_NOTE = ["H I (1H) fine-structure levels above the 1s ground level, NIST ASD 5.12, file levels/H_I_levels_cm-1.csv",
          "asd_flag: measured = no brackets in ASD; interpolated = [ ]; calculated = ( )",
          "written by evals/atomic/_tools/extract.py"]


# ---------------------------------------------------------------- ionization energies
def ionization():
    rows = []
    for r in asd_rows(ASD / "ionization/H-C_ionization_energies_eV.csv"):
        z, charge = int(r["At. num"]), int(r["Ion Charge"].replace("+", ""))
        rows.append((z, z - charge, r["Sp. Name"].replace(" ", "_"), r["Ionization Energy (eV)"], r["Uncertainty (eV)"],
                     FLAG[(r["Prefix"], r["Suffix"])], r["References"].replace(",", ";")))
    return rows


ION_HEAD = ["Z", "N_electrons", "spectrum", "ionization_energy_eV", "unc_eV", "asd_flag", "asd_reference"]
ION_NOTE = ["ground-level ionization energies, NIST ASD 5.12, file ionization/H-C_ionization_energies_eV.csv",
            "asd_flag: measured = no brackets in ASD; interpolated = [ ] (semi-empirical); calculated = ( ) (theoretical)",
            "written by evals/atomic/_tools/extract.py"]


# ---------------------------------------------------------------- two-electron levels
def two_electron_levels(max_n=2):
    """Levels 1s nl of He I, Li II, Be III, B IV, C V with n <= max_n, as ionization energies limit - level."""
    rows = []
    for z, name in [(2, "He_I"), (3, "Li_II"), (4, "Be_III"), (5, "B_IV"), (6, "C_V")]:
        table = asd_rows(ASD / f"levels/{name}_levels_cm-1.csv")
        limit = next(r for r in table if r["Term"] == "Limit")
        for r in table:
            conf, term, jj = r["Configuration"], r["Term"], r["J"]
            if conf == "1s2":
                n, l = 1, 0
            else:
                m = re.fullmatch(r"1s\.(\d+)([a-z])", conf)
                if not m:
                    continue
                n, l = int(m.group(1)), ORBITAL.index(m.group(2))
            if n > max_n or not re.fullmatch(r"\d+", jj):
                continue
            t = re.fullmatch(r"(\d)([A-Z])\*?", term)
            spin, big_l = (int(t.group(1)) - 1) // 2, LETTER.index(t.group(2))
            rows.append((z, name, n, big_l, spin, int(jj), r["Level (cm-1)"], r["Uncertainty (cm-1)"],
                         FLAG[(r["Prefix"], r["Suffix"])], limit["Level (cm-1)"], limit["Uncertainty (cm-1)"],
                         FLAG[(limit["Prefix"], limit["Suffix"])]))
    return rows


TWO_HEAD = ["Z", "spectrum", "n", "L", "S", "J", "level_cm-1", "unc_cm-1", "asd_flag", "limit_cm-1", "limit_unc_cm-1", "limit_flag"]
TWO_NOTE = ["levels 1s nl (2S+1)L_J of two-electron spectra and the first ionization limit, NIST ASD 5.12, files levels/*_levels_cm-1.csv",
            "asd_flag: measured = no brackets in ASD; interpolated = [ ] (semi-empirical); calculated = ( ) (theoretical)",
            "for Li II, Be III, B IV the ASD uncertainty is that of (limit - level); see SOURCES.md",
            "written by evals/atomic/_tools/extract.py"]


if __name__ == "__main__":
    nuc = nuclei()
    for name in ("hydrogen-gross-structure", "hydrogen-fine-structure", "hydrogen-lamb-shift", "hydrogen-levels-ppb"):
        write(OUT / name / "data/h1_levels.csv", H_HEAD, hydrogen_levels(), H_NOTE)
        write(OUT / name / "data/nuclei.csv", NUCLEI_HEAD, nuc[:1], NUCLEI_NOTE)
    ion = ionization()
    write(OUT / "hydrogenlike-ions-ground-state/data/ionization.csv", ION_HEAD, [r for r in ion if r[1] == 1], ION_NOTE)
    write(OUT / "hydrogenlike-ions-ground-state/data/nuclei.csv", NUCLEI_HEAD, nuc, NUCLEI_NOTE)
    write(OUT / "helium-like-ground-state/data/ionization.csv", ION_HEAD, [r for r in ion if r[1] == 2], ION_NOTE)
    write(OUT / "helium-like-ground-state/data/nuclei.csv", NUCLEI_HEAD, nuc[1:], NUCLEI_NOTE)
    write(OUT / "helium-like-n2-levels/data/levels.csv", TWO_HEAD, two_electron_levels(), TWO_NOTE)
    write(OUT / "helium-like-n2-levels/data/nuclei.csv", NUCLEI_HEAD, nuc[1:], NUCLEI_NOTE)
    write(OUT / "ionization-energies-h-to-c/data/ionization.csv", ION_HEAD, ion, ION_NOTE)
    write(OUT / "ionization-energies-h-to-c/data/nuclei.csv", NUCLEI_HEAD, nuc, NUCLEI_NOTE)
