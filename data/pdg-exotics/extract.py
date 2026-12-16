#!/usr/bin/env python3
"""Extract from the PDG 2025 database the exotic hadrons with hidden or double charm and the ordinary hadrons
they could be made of.

    python3 data/pdg-exotics/extract.py [path/to/pdgall-2025-v0.2.0.sqlite]

Reads the PDG API database (64 MB, not vendored; default under the uploads root) and the PDG mass table already
vendored in data/pdg-2025/, and rewrites two CSV files next to this script.  Nothing is typed by hand except the
list of PDG identifiers and Monte Carlo particle numbers that says which rows to take.

exotic_states.csv     mass (the row of 'pdgdata' of edition 2025 for '<id>M'), charge and quantum numbers
                      (table 'pdgparticle') of each state
ordinary_hadrons.csv  mass of each charge state from data/pdg-2025/mass_width_2025.txt (by Monte Carlo number),
                      quantum numbers from 'pdgparticle', quark content decoded from the Monte Carlo number
"""
import csv
import os
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT = Path(os.environ.get("PE_UPLOADS", str(Path.home() / "Uploads"))) / "05_particle-physics-datasets/data/pdg/pdgall-2025-v0.2.0.sqlite"
MASS_TABLE = HERE.parent / "pdg-2025" / "mass_width_2025.txt"

# PDG identifiers of the states listed as incompatible with quark-antiquark or three-quark structure that
# contain two charm quarks or a charm-anticharm pair, plus the chi_c1(3872) ("a candidate for an exotic structure").
EXOTIC = ["M176", "M265", "M210", "M213", "B185", "B171", "B186", "B172", "B204", "B205", "M268"]
# Monte Carlo particle numbers of the ground-state hadrons offered as possible constituents.
ORDINARY = [211, 111, 2212, 2112, 421, 411, 423, 413, 431, 433, 441, 443,
            4122, 4222, 4212, 4112, 4224, 4214, 4114, 4232, 4132, 4322, 4312, 4324, 4314]
FLAVOUR = {1: "d", 2: "u", 3: "s", 4: "c", 5: "b"}


def quark_content(mcid):
    """Valence quarks from the Monte Carlo numbering scheme (digits n_q1 n_q2 n_q3 before the spin digit)."""
    q1, q2, q3 = (mcid // 1000) % 10, (mcid // 100) % 10, (mcid // 10) % 10
    if q1:                                              # baryon
        return " ".join(FLAVOUR[q] for q in (q1, q2, q3))
    if q2 == q3:                                        # flavour-neutral meson
        return f"{FLAVOUR[q2]} {FLAVOUR[q2]}bar" if q2 > 2 else "(u ubar, d dbar)"
    # the heavier flavour q2 enters a positive-number meson as a quark if it is up-type, as an antiquark otherwise
    return f"{FLAVOUR[q2]} {FLAVOUR[q3]}bar" if q2 % 2 == 0 else f"{FLAVOUR[q3]} {FLAVOUR[q2]}bar"


def mass_table():
    masses = {}
    for line in MASS_TABLE.read_text().splitlines():
        if line.startswith("*") or not line.strip():
            continue
        ids = [int(field) for field in (line[0:8], line[8:16], line[16:24], line[24:32]) if field.strip()]
        if not line[33:51].strip():
            continue
        mass, plus, minus = float(line[33:51]), float(line[52:60]), float(line[61:69])
        for mcid in ids:
            masses[mcid] = (mass, plus, abs(minus))
    return masses


def main(path):
    db = sqlite3.connect(path)
    edition = db.execute("select value from pdginfo where name='edition'").fetchone()[0]
    with open(HERE / "exotic_states.csv", "w", newline="") as handle:
        out = csv.writer(handle, lineterminator="\n")
        out.writerow(["pdgid", "name", "charge", "isospin", "g_parity", "spin", "parity", "c_parity", "mass_mev", "error_plus_mev",
                      "error_minus_mev", "value_type", "in_summary_table", "display"])
        for pdgid in EXOTIC:
            name, charge, i, g, j, p, c = db.execute(
                "select name, charge, quantum_i, quantum_g, quantum_j, quantum_p, quantum_c from pdgparticle "
                "where pdgid = ? and charge >= 0 order by charge desc", (pdgid,)).fetchone()
            rows = db.execute(
                "select d.value, d.error_positive, d.error_negative, d.unit_text, d.value_type, d.in_summary_table, d.display_value_text "
                "from pdgid p join pdgdata d on d.pdgid_id = p.id where p.pdgid = ? and d.edition = ? and d.limit_type is null",
                (pdgid + "M", edition)).fetchall()
            assert len(rows) == 1 and rows[0][3] == "MeV", (pdgid, rows)
            value, plus, minus, _, value_type, summary, display = rows[0]
            out.writerow([pdgid, name, int(charge), i or "?", g or "", j or "?", p or "?", c or "", repr(value), repr(plus), repr(minus),
                          value_type, summary, display])
    masses = mass_table()
    with open(HERE / "ordinary_hadrons.csv", "w", newline="") as handle:
        out = csv.writer(handle, lineterminator="\n")
        out.writerow(["mcid", "name", "quarks", "charge", "isospin", "spin", "parity", "mass_mev", "error_plus_mev", "error_minus_mev"])
        for mcid in ORDINARY:
            name, charge, i, j, p = db.execute(
                "select name, charge, quantum_i, quantum_j, quantum_p from pdgparticle where mcid = ?", (mcid,)).fetchone()
            mass, plus, minus = masses[mcid]
            out.writerow([mcid, name, quark_content(mcid), int(charge), i, j, p, repr(round(mass * 1000, 6)), repr(round(plus * 1000, 6)), repr(round(minus * 1000, 6))])
    print(f"edition {edition}: {len(EXOTIC)} exotic states, {len(ORDINARY)} ordinary hadrons written")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else DEFAULT)
