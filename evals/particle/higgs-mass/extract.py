"""Extract the Higgs boson mass measurements that enter the PDG 2025 average, and the Fermi constant.

Run from anywhere:  python3 extract.py
Reads   ~/Uploads/05_particle-physics-datasets/data/pdg/pdgall-2025-v0.2.0.sqlite   (node S126M, 'H MASS')
        ~/Uploads/05_particle-physics-datasets/data/constants/codata_allascii.txt    (CODATA 2022)
Writes  data/higgs_mass.csv, data/fermi_constant.txt
Nothing is typed.
"""
import sqlite3
from pathlib import Path

UPLOADS = Path.home() / "Uploads/05_particle-physics-datasets/data"
OUT = Path(__file__).resolve().parent / "data"
OUT.mkdir(exist_ok=True)

db = sqlite3.connect(UPLOADS / "pdg/pdgall-2025-v0.2.0.sqlite")
query = """select r.document_id, r.publication_name, m.technique, m.comment, v.value, v.error_positive, v.error_negative,
                  v.unit_text
           from pdgmeasurement m join pdgmeasurement_values v on v.pdgmeasurement_id = m.id
                join pdgreference r on r.id = m.pdgreference_id
           where m.pdgid = 'S126M' and v.column_name = 'VALUE' and v.used_in_average = 1 order by m.sort"""
lines = ["# Higgs boson mass: the measurements PDG 2025 uses in its average (pdgid S126M, used_in_average = 1).",
         "# sigma_GeV: total uncertainty as stored by PDG (statistical and systematic in quadrature where both are given).",
         "m_GeV,sigma_GeV,experiment,reference,comment"]
for document, publication, technique, comment, value, plus, minus, unit in db.execute(query):
    assert unit == "GeV" and abs(plus - minus) < 1e-12
    lines.append(f"{value},{plus:.6g},{technique},\"{document}, {publication}\",\"{comment}\"")
(OUT / "higgs_mass.csv").write_text("\n".join(lines) + "\n")
print((OUT / "higgs_mass.csv").read_text())
average = db.execute("select display_value_text from pdgdata where pdgid = 'S126M' and edition = '2025'").fetchone()[0]
print("PDG 2025 average for comparison:", average, "GeV")

for line in (UPLOADS / "constants/codata_allascii.txt").read_text().splitlines():
    if line.startswith("Fermi coupling constant"):
        value = line[60:85].replace(" ", "")
        uncertainty = line[85:110].replace(" ", "")
        unit = line[110:].strip()
        text = ("# Fermi coupling constant G_F/(hbar c)^3, CODATA 2022 (codata_allascii.txt)\n"
                f"value {value}\nuncertainty {uncertainty}\nunit {unit}\n")
        (OUT / "fermi_constant.txt").write_text(text)
        print(text)
