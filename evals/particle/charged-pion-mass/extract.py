"""Extract the charged pion mass from the PDG 2025 database.

Run from anywhere:  python3 extract.py
Reads   ~/Uploads/05_particle-physics-datasets/data/pdg/pdgall-2025-v0.2.0.sqlite   (node S008M, 'pi+- MASS')
Writes  data/pion_mass.csv
Nothing is typed.
"""
import sqlite3
from pathlib import Path

SRC = Path.home() / "Uploads/05_particle-physics-datasets/data/pdg/pdgall-2025-v0.2.0.sqlite"
OUT = Path(__file__).resolve().parent / "data" / "pion_mass.csv"

db = sqlite3.connect(SRC)
value, plus, minus, unit, kind, scale = db.execute(
    "select value, error_positive, error_negative, unit_text, value_type, scale_factor from pdgdata "
    "where pdgid = 'S008M' and edition = '2025' and in_summary_table = 1").fetchone()
assert unit == "MeV" and abs(plus - minus) < 1e-12
mcid = db.execute("select mcid from pdgparticle where name = 'pi+'").fetchone()[0]
OUT.parent.mkdir(exist_ok=True)
OUT.write_text("# Charged pion mass, PDG 2025 summary-table value (pdgid S008M, value_type " + kind +
               f", uncertainty includes the PDG scale factor {scale}).\n"
               "pdg_mc_number,mass_MeV,sigma_MeV\n" + f"{mcid},{value:.8f},{plus:.8f}\n")
print(OUT.read_text())
