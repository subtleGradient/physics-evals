#!/usr/bin/env python3
"""Extract the handful of PDG 2025 summary values that the particle evals use.

    python3 data/pdg-2025/extract.py [path/to/pdgall-2025-v0.2.0.sqlite]

Reads the PDG API database (64 MB, not vendored; default location under the
uploads root) and rewrites data/pdg-2025/summary_values.csv.  One row per
quantity: the row of table 'pdgdata' with edition 2025 that is flagged
in_summary_table, joined to its identifier.  Nothing is typed by hand.

The database's numeric 'value' column and its 'display_value_text' agree to the
displayed precision for every row used, with one exception: for the W mass the
numeric column still holds 80.377 +- 0.012 (the value of earlier editions) while
the display text, and the PDG's 2025 mass table (mass_width_2025.txt, vendored
here), give 80.3692 +- 0.0133.  Rows where the two differ by more than one unit
of the last displayed digit are taken from the display text and marked.
"""
import csv
import os
import re
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT = Path(os.environ.get("PE_UPLOADS", str(Path.home() / "Uploads"))) / "05_particle-physics-datasets/data/pdg/pdgall-2025-v0.2.0.sqlite"

# (key used by the evals, PDG identifier)
WANTED = [
    ("w_mass", "S043M"), ("z_mass", "S044M"), ("higgs_mass", "S126M"),
    ("electron_anomaly", "S003MM"), ("muon_anomaly", "S004MM"),
    ("electron_mass", "S003M"), ("muon_mass", "S004M"), ("tau_mass", "S035M"),
    ("muon_mean_life", "S004T"), ("tau_mean_life", "S035T"),
    ("tau_to_mu_nu_nu", "S035.1"), ("tau_to_e_nu_nu", "S035.2"),
]
DISPLAY = re.compile(r"^\(?([-+0-9.]+)\+-([0-9.]+)\)?(?:E([-+]?\d+))?$")


def from_display(text, power):
    """(value, error, last displayed digit) parsed from 'v+-e' or '(v+-e)En', times 10^power
    (the database's display_power_of_ten, which already contains the per-cent factor);
    None if the text has another shape."""
    match = DISPLAY.match(text.replace(" ", ""))
    if not match:
        return None
    scale = 10.0 ** (int(match.group(3) or 0) + power)
    digits = len(match.group(2).split(".")[1]) if "." in match.group(2) else 0
    return float(match.group(1)) * scale, float(match.group(2)) * scale, 10.0 ** -digits * scale


def main(path):
    db = sqlite3.connect(path)
    edition = db.execute("select value from pdginfo where name='edition'").fetchone()[0]
    rows = []
    for key, pdgid in WANTED:
        found = db.execute(
            "select p.description, d.value, d.error_positive, d.error_negative, d.unit_text, d.value_type, "
            "d.display_value_text, d.display_power_of_ten, d.scale_factor "
            "from pdgid p join pdgdata d on d.pdgid_id = p.id "
            "where p.pdgid = ? and d.edition = ? and d.in_summary_table = 1 and d.limit_type is null", (pdgid, edition)).fetchall()
        if len(found) != 1:
            sys.exit(f"{pdgid}: expected one summary row, found {len(found)}")
        description, value, plus, minus, unit, kind, display, power, scale = found[0]
        note = ""
        shown = from_display(display, power or 0)
        if shown and abs(shown[0] - value) > shown[2]:
            note = f"numeric column held {value:g} +{plus:g} -{minus:g}; display text used"
            value, plus, minus = shown[0], shown[1], shown[1]
        rows.append([key, pdgid, description, repr(value), repr(plus), repr(minus), unit, kind, display,
                     "" if scale is None else repr(scale), note])
    # The W mass has a second entry printed below the summary value: the CDF II measurement of
    # 2022, which the PDG does not include in its average.  Kept for the w-mass eval's README.
    extra = db.execute(
        "select p.description, d.value, d.error_positive, d.error_negative, d.unit_text, d.value_type, d.display_value_text "
        "from pdgid p join pdgdata d on d.pdgid_id = p.id "
        "where p.pdgid = 'S043M' and d.edition = ? and d.value_type = 'OM'", (edition,)).fetchall()
    if len(extra) != 1:
        sys.exit(f"S043M: expected one extra entry of type OM, found {len(extra)}")
    description, value, plus, minus, unit, kind, display = extra[0]
    rows.append(["w_mass_not_in_average", "S043M", description, repr(value), repr(plus), repr(minus), unit, kind, display, "",
                 "extra entry printed below the summary value (pdgdoc: value_type OM)"])
    with open(HERE / "summary_values.csv", "w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["key", "pdgid", "description", "value", "error_plus", "error_minus", "unit", "value_type",
                         "display_value_text", "scale_factor", "note"])
        writer.writerows(rows)
    print(f"wrote {len(rows)} rows from edition {edition}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else DEFAULT)
