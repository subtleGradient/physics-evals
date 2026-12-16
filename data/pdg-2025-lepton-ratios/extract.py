#!/usr/bin/env python3
"""Extract the PDG 2025 averages of ratios of decay rates that differ only in the flavour of the lepton.

    python3 data/pdg-2025-lepton-ratios/extract.py [path/to/pdgall-2025-v0.2.0.sqlite]

Reads the PDG API database (64 MB, not vendored; default location under the uploads root) and
rewrites ratios.csv (one row per ratio: the row of table 'pdgdata' with edition 2025 and value
type AC, "our average") and measurements.csv (the measurements the PDG lists under each ratio,
with year and whether it enters the average).  Nothing is typed by hand.
"""
import csv
import os
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT = Path(os.environ.get("PE_UPLOADS", str(Path.home() / "Uploads"))) / "05_particle-physics-datasets/data/pdg/pdgall-2025-v0.2.0.sqlite"

# (key used by the eval, PDG identifier)
WANTED = [
    ("pi_e_over_mu", "S008R10"), ("k_e_over_mu", "S010R28"),
    ("z_mu_over_e", "S044R3"), ("z_tau_over_e", "S044R19"), ("z_tau_over_mu", "S044R37"),
    ("w_mu_over_e", "S043R3"), ("w_tau_over_e", "S043R7"), ("w_tau_over_mu", "S043R16"),
]


def main():
    database = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT
    connection = sqlite3.connect(database)
    with open(HERE / "ratios.csv", "w", newline="") as ratios_file, open(HERE / "measurements.csv", "w", newline="") as measurements_file:
        ratios = csv.writer(ratios_file, lineterminator="\n")
        measurements = csv.writer(measurements_file, lineterminator="\n")
        ratios.writerow(["key", "pdgid", "description", "value", "error_plus", "error_minus", "value_type", "display_value_text", "display_power_of_ten", "scale_factor"])
        measurements.writerow(["key", "pdgid", "document", "year", "technique", "value_text", "used_in_average"])
        for key, pdgid in WANTED:
            rows = connection.execute(
                "select i.description, d.value, d.error_positive, d.error_negative, d.value_type, d.display_value_text,"
                " d.display_power_of_ten, d.scale_factor from pdgid i join pdgdata d on d.pdgid_id = i.id"
                " where i.pdgid = ? and d.edition = '2025' and d.value_type = 'AC'", (pdgid,)).fetchall()
            if len(rows) != 1:
                raise SystemExit(f"{pdgid}: expected one 2025 average, found {len(rows)}")
            ratios.writerow([key, pdgid, *rows[0]])
            for row in connection.execute(
                    "select r.document_id, r.publication_year, m.technique, v.value_text, v.used_in_average"
                    " from pdgmeasurement m join pdgreference r on m.pdgreference_id = r.id"
                    " join pdgmeasurement_values v on v.pdgmeasurement_id = m.id where m.pdgid = ? order by m.sort", (pdgid,)):
                measurements.writerow([key, pdgid, row[0].strip(), row[1], row[2], row[3], row[4]])


if __name__ == "__main__":
    main()
