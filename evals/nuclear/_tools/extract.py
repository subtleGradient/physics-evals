#!/usr/bin/env python3
"""Build every data/ file of the nuclear ground-state evals from the raw tables in ~/Uploads.

Run:  python3 evals/nuclear/_tools/extract.py        (from the repository root; rewrites data/ in place)

Sources (nothing is typed in; every number below is read from these two files):

  AME   ~/Uploads/05_particle-physics-datasets/data/nuclear/mass_1.mas20.txt
        Atomic Mass Evaluation 2020 (Huang et al., Wang et al., Chin. Phys. C 45 (2021) 030002, 030003),
        file mass.mas20, fixed-width as described in its own header:
        a1,i3,i5,i5,i5,1x,a3,a4,1x,f14.6,f12.6,f13.5,1x,f10.5,...
        N = cols 5-9, Z = cols 10-14, A = cols 15-19, element = cols 21-23,
        binding energy per nucleon [keV] = cols 55-67, its uncertainty = cols 69-78 (1-based).
        A '#' in the binding-energy field marks a value estimated from systematics, not measured: dropped.
  NN    ~/Uploads/30_buqeye-nn-scattering-observables-pwa93/buqeyebox/nn_scattering/NN-online-Observables.h5
        (BUQEYE collaboration's copy of the NN-OnLine observables, https://github.com/buqeye/buqeyebox,
        commit edaec4b5): datasets '<model>/T Lab' [MeV] and '<model>/SGT' [mb], the neutron-proton
        total cross section of the Nijmegen partial-wave analysis PWA93 and of the potentials
        Nijm I, Nijm II and Reid93 fitted to the same scattering data.
  BE2   ~/Uploads/35_reference-pdfs-3/1312.5975_Pritychenko-BE2-evaluation.pdf
        B. Pritychenko, M. Birch, B. Singh, M. Horoi, 'Tables of E2 transition probabilities from the
        first 2+ states in even-even nuclei', arXiv:1312.5975 (At. Data Nucl. Data Tables 107 (2016) 1),
        Table 3, column 'E2+1 (keV)': read with 'pdftotext -layout' and parsed by read_e2plus() below.
        Cross-checked against the 17 even-even nuclides that have an IAEA level file in
        ~/Uploads/29_iaea-livechart-levels-gammas-radii/levels/ (see check_e2plus()).
  IAEA  ~/Uploads/29_iaea-livechart-levels-gammas-radii/ground_states_all_nuclides_incl_charge_radii.csv
        IAEA LiveChart of Nuclides, ground-state export; columns z, n, symbol, radius, unc_r [fm].

Splits.  A nuclide (Z, N) belongs to the 'even' half when the first byte of sha256("Z,N") is even,
else to the 'odd' half.  The hash has nothing to do with physics, so the halves are statistically alike.
  fit region      Z >= 8, N >= 8, A < 150:   even half -> *-train, odd half -> *-holdout
                  (the alpha-conjugate nuclides N = Z = 2k up to 40Ca are kept out of *-train, so that
                  the alpha-conjugate-* evals are out of sample for every theory)
  extrapolation   Z >= 8, N >= 8, A >= 200:  all nuclides
  (150 <= A < 200 is left unused, as a gap between the region fitted and the region extrapolated to.)
"""
import csv
import hashlib
import os
from pathlib import Path

UPLOADS = Path(os.path.expanduser("~/Uploads"))
AME = UPLOADS / "05_particle-physics-datasets/data/nuclear/mass_1.mas20.txt"
NN = UPLOADS / "30_buqeye-nn-scattering-observables-pwa93/buqeyebox/nn_scattering/NN-online-Observables.h5"
BE2 = UPLOADS / "35_reference-pdfs-3/1312.5975_Pritychenko-BE2-evaluation.pdf"
LEVELS = UPLOADS / "29_iaea-livechart-levels-gammas-radii/levels"
IAEA = UPLOADS / "29_iaea-livechart-levels-gammas-radii/ground_states_all_nuclides_incl_charge_radii.csv"
HERE = Path(__file__).resolve().parent.parent


def half(Z, N):
    return "even" if hashlib.sha256(f"{Z},{N}".encode()).digest()[0] % 2 == 0 else "odd"


def read_ame():
    """(Z, N) -> (symbol, total binding energy [keV], uncertainty [keV]); measured values only."""
    lines = AME.read_text().split("\n")
    start = next(i for i, line in enumerate(lines) if line.startswith("1N-Z")) + 2
    out = {}
    for line in lines[start:]:
        if len(line) < 80:
            continue
        N, Z, A = int(line[4:9]), int(line[9:14]), int(line[14:19])
        symbol = line[20:23].strip()
        per_nucleon, unc = line[54:67].strip(), line[68:78].strip()
        if "#" in per_nucleon or "*" in per_nucleon:
            continue
        assert A == Z + N
        out[(Z, N)] = (symbol, float(per_nucleon) * A, float(unc) * A)
    return out


def read_radii():
    """(Z, N) -> (symbol, rms charge radius [fm], uncertainty [fm])."""
    out = {}
    with open(IAEA, newline="") as handle:
        for row in csv.DictReader(handle):
            if row["radius"].strip() == "":
                continue
            out[(int(row["z"]), int(row["n"]))] = (row["symbol"], float(row["radius"]), float(row["unc_r"]))
    return out


def element_numbers():
    with open(IAEA, newline="") as handle:
        return {row["symbol"]: int(row["z"]) for row in csv.DictReader(handle)}


def read_e2plus():
    """(Z, N) -> (symbol, E(2+_1) [keV] as printed, uncertainty [keV] or None, flag, line of the pdftotext output).

    Table 3 lists each even-even nuclide as 'A El' at the left margin.  The energy of the first 2+
    state is the first entry in the second column (text columns 15 to 20): on the nuclide's own line
    when the row has no B(E2) data, otherwise on a following line.  Entries look like '1779.030(11)',
    '4438.91 (31)', '964' (no uncertainty given) or '873.6(2)*'."""
    import re
    import subprocess
    text = subprocess.run(["pdftotext", "-layout", str(BE2), "-"], capture_output=True, text=True, check=True).stdout
    lines = text.split("\n")
    first = next(i for i, line in enumerate(lines) if line.strip() == "Table 3")
    last = next(i for i, line in enumerate(lines) if line.strip() == "Table 4")
    nuclide = re.compile(r"^\s{0,4}(\d{1,3}) ([A-Z][a-z]?)(\s|$)")
    energy = re.compile(r"(\d+(?:\.\d+)?)(?:\s?\((\d+)\))?(\*?)")
    numbers = element_numbers()
    out, current = {}, None

    def store(match, line_number):
        value, digits, flag = match.groups()
        unc = None
        if digits is not None:                       # '(31)' counts units of the last printed decimal
            decimals = len(value.split(".")[1]) if "." in value else 0
            unc = int(digits) * 10.0 ** (-decimals)
        A, symbol = current
        Z = numbers[symbol]
        out[(Z, A - Z)] = (symbol, value, unc, flag, line_number)

    for i in range(first, last):
        line = lines[i]
        head = nuclide.match(line)
        if head:
            current = (int(head.group(1)), head.group(2))
            same_line = energy.fullmatch(line[head.end():36].strip())
            if same_line and line[head.end():15].strip() == "":
                store(same_line, i + 1)
                current = None
            continue
        if lines[i - 1].startswith("Nuclide"):          # repeated page header: the subscript '1' of E(2+_1)
            continue
        indent = len(line) - len(line.lstrip())
        if current and 14 <= indent <= 20:
            below = energy.fullmatch(line.strip())
            if below:
                store(below, i + 1)
                current = None
    return out


def check_e2plus(table):
    """Compare with the first 2+ level in each IAEA level file; returns {(Z, N): (table, IAEA)} where they differ by > 0.1%."""
    differ = {}
    for path in sorted(LEVELS.glob("*_levels.csv")):
        with open(path, newline="") as handle:
            rows = list(csv.DictReader(handle))
        key = (int(rows[0]["z"]), int(rows[0]["n"]))
        first_2plus = next((float(r["energy"]) for r in rows if r["jp"].strip() == "2+"), None)
        if key in table and first_2plus is not None:
            printed = float(table[key][1])
            if abs(printed - first_2plus) > 1.0e-3 * first_2plus:
                differ[key] = (printed, first_2plus)
    return differ


def write(eval_id, name, header, columns, rows):
    directory = HERE / eval_id / "data"
    directory.mkdir(parents=True, exist_ok=True)
    with open(directory / name, "w") as handle:
        for line in header:
            handle.write(f"# {line}\n")
        handle.write(",".join(columns) + "\n")
        for row in rows:
            handle.write(",".join(str(v) for v in row) + "\n")
    print(f"{eval_id}/data/{name}: {len(rows)} rows")


def main():
    ame, radii = read_ame(), read_radii()
    few = [(1, 1), (1, 2), (2, 1), (2, 2)]
    alpha = [(2 * k, 2 * k) for k in range(1, 11)]

    # ---- binding energies ------------------------------------------------------------------
    head = ["total binding energy B = (Z m(1H) + N m_n - m_atom) c^2, AME2020 (mass_1.mas20.txt), measured values only",
            "B_keV = (binding energy per nucleon, cols 55-67) * A;  unc_keV = (cols 69-78) * A",
            "built by evals/nuclear/_tools/extract.py; do not edit by hand"]
    cols = ["Z", "N", "symbol", "B_keV", "unc_keV"]
    fmt = lambda key: (key[0], key[1], ame[key][0], f"{ame[key][1]:.4f}", f"{ame[key][2]:.4f}")
    heavy = sorted(k for k in ame if k[0] >= 8 and k[1] >= 8)
    region = [k for k in heavy if sum(k) < 150]
    train = [fmt(k) for k in region if half(*k) == "even" and k not in alpha]
    hold = [fmt(k) for k in region if half(*k) == "odd"]
    extra = [fmt(k) for k in heavy if sum(k) >= 200]
    write("nuclear-binding-train", "binding.csv", head + ["selection: Z >= 8, N >= 8, A < 150, even half of the hash split, without N = Z = 2k <= 20"], cols, train)
    for eval_id in ("nuclear-binding-holdout", "nuclear-binding-holdout-fine"):
        write(eval_id, "binding.csv", head + ["selection: Z >= 8, N >= 8, A < 150, odd half of the hash split"], cols, hold)
    write("nuclear-binding-extrapolation", "binding.csv", head + ["selection: Z >= 8, N >= 8, A >= 200"], cols, extra)

    write("few-nucleon-binding", "binding.csv", head + ["selection: every particle-stable nuclide with 2 <= A <= 4"], cols, [fmt(k) for k in few])
    write("alpha-conjugate-binding", "binding.csv", head + ["selection: N = Z = 2k, k = 1..10 (4He to 40Ca)"], cols, [fmt(k) for k in alpha])

    # ---- charge radii ----------------------------------------------------------------------
    head = ["rms charge radius, IAEA LiveChart ground-state export (columns radius, unc_r), fm",
            "built by evals/nuclear/_tools/extract.py; do not edit by hand"]
    cols = ["Z", "N", "symbol", "r_fm", "unc_fm"]
    fmt = lambda key: (key[0], key[1], radii[key][0], f"{radii[key][1]:.4f}", f"{radii[key][2]:.4f}")
    heavy = sorted(k for k in radii if k[0] >= 8 and k[1] >= 8)
    region = [k for k in heavy if sum(k) < 150]
    write("charge-radius-train", "radii.csv", head + ["selection: Z >= 8, N >= 8, A < 150, even half of the hash split, without N = Z = 2k <= 20"], cols,
          [fmt(k) for k in region if half(*k) == "even" and k not in alpha])
    for eval_id in ("charge-radius-holdout", "charge-radius-holdout-fine"):
        write(eval_id, "radii.csv", head + ["selection: Z >= 8, N >= 8, A < 150, odd half of the hash split"], cols,
              [fmt(k) for k in region if half(*k) == "odd"])
    write("charge-radius-extrapolation", "radii.csv", head + ["selection: Z >= 8, N >= 8, A >= 200"], cols,
          [fmt(k) for k in heavy if sum(k) >= 200])
    write("few-nucleon-charge-radius", "radii.csv", head + ["selection: every particle-stable nuclide with 2 <= A <= 4"], cols,
          [fmt(k) for k in few])
    write("alpha-conjugate-charge-radius", "radii.csv",
          head + ["selection: N = Z = 2k, k = 1..10 (4He to 40Ca) with a measured radius (8Be is unbound and has none)"], cols,
          [fmt(k) for k in alpha if k in radii])

    # ---- first 2+ states of even-even nuclei -------------------------------------------------
    e2 = read_e2plus()
    differ = check_e2plus(e2)
    print("E(2+): parsed", len(e2), "nuclides; disagreements with IAEA level files:", differ)
    # 64Ge: Table 3 prints 1128.2(4) keV; the IAEA (ENSDF) level file has the first 2+ state at 901.7 keV.
    # The table entry is taken to be a misprint and is replaced by the IAEA value, uncertainty as in that file.
    assert set(differ) == {(32, 32)}
    with open(LEVELS / "64ge_levels.csv", newline="") as handle:
        row = next(r for r in csv.DictReader(handle) if r["jp"].strip() == "2+")
    e2[(32, 32)] = ("Ge", row["energy"], float(row["unc_e"]), "iaea", 0)
    head = ["energy of the first 2+ state of even-even nuclei, keV: Pritychenko et al., arXiv:1312.5975, Table 3, column E(2+_1)",
            "unc_keV empty where the table prints none; flag '*' as printed in the table; flag 'iaea': value replaced, see SOURCES.md",
            "pdf_line = line of 'pdftotext -layout' output the value was read from",
            "built by evals/nuclear/_tools/extract.py; do not edit by hand"]
    cols = ["Z", "N", "symbol", "E_keV", "unc_keV", "flag", "pdf_line", "half"]
    fmt = lambda key: (key[0], key[1], e2[key][0], e2[key][1], "" if e2[key][2] is None else f"{e2[key][2]:g}", e2[key][3], e2[key][4], half(*key))
    heavy = sorted(k for k in e2 if k[0] >= 8 and k[1] >= 8)
    write("first-2plus-energy", "e2plus.csv",
          head + ["selection: Z >= 8, N >= 8; half = hash split (fits may use 'even', the score is on 'odd')"], cols,
          [fmt(k) for k in heavy])

    # ---- neutron-proton total cross section -------------------------------------------------
    import h5py
    import numpy as np
    with h5py.File(NN, "r") as f:
        T = f["pwa93/T Lab"][:]
        models = ["pwa93", "nijm1", "nijm2", "reid93"]
        for m in models:
            assert np.array_equal(f[f"{m}/T Lab"][:], T)
        sgt = np.array([f[f"{m}/SGT"][:] for m in models])
    keep = T <= 30.0
    half_range = 0.5 * (sgt.max(axis=0) - sgt.min(axis=0))
    rows = [(f"{t:.1f}", f"{s:.5f}", f"{h:.5f}") for t, s, h in zip(T[keep], sgt[0][keep], half_range[keep])]
    write("np-total-cross-section", "sgt.csv",
          ["neutron-proton total cross section from the Nijmegen partial-wave analysis PWA93 (an analysis of data, not raw data)",
           "sigma_mb = pwa93/SGT; half_range_mb = (max - min)/2 over pwa93, nijm1, nijm2, reid93 at the same energy",
           "source: NN-online-Observables.h5 (BUQEYE buqeyebox); selection: T_lab <= 30 MeV",
           "built by evals/nuclear/_tools/extract.py; do not edit by hand"],
          ["T_lab_MeV", "sigma_mb", "half_range_mb"], rows)


if __name__ == "__main__":
    main()
