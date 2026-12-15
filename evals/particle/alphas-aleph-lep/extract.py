"""Extract alpha_s(sqrt(s)) from the HEPData record of ALEPH, Eur. Phys. J. C 35 (2004) 457 (INSPIRE 636645).

Run from anywhere:  python3 extract.py
Reads   ~/Uploads/05_particle-physics-datasets/data/hepdata/HEPData-ins636645-v1.zip, member Table_52.yaml
Writes  data/alphas_q.csv
Nothing is typed: every number in the output comes from the YAML member.
"""
import zipfile
from pathlib import Path

import yaml

SRC = Path.home() / "Uploads/05_particle-physics-datasets/data/hepdata/HEPData-ins636645-v1.zip"
OUT = Path(__file__).resolve().parent / "data" / "alphas_q.csv"

archive = zipfile.ZipFile(SRC)
member = [n for n in archive.namelist() if n.endswith("Table_52.yaml")][0]
table = yaml.safe_load(archive.read(member))
q = [row["value"] for row in table["independent_variables"][0]["values"]]
lines = ["# ALEPH event shapes, 'Combined results for ALPHAS' (HEPData Table 52).  Source: " + SRC.name + " : " + member,
         "# The record labels the uncertainties stat, sys, sys, sys; the three 'sys' are kept in the record's order.",
         "# columns: sqrt_s_GeV, alpha_s, stat, sys1, sys2, sys3  (absolute uncertainties)",
         "sqrt_s_GeV,alpha_s,stat,sys1,sys2,sys3"]
for qi, row in zip(q, table["dependent_variables"][0]["values"]):
    labels = [e["label"] for e in row["errors"]]
    assert labels == ["stat", "sys", "sys", "sys"], labels
    lines.append(",".join(str(x) for x in [qi, row["value"]] + [e["symerror"] for e in row["errors"]]))
OUT.parent.mkdir(exist_ok=True)
OUT.write_text("\n".join(lines) + "\n")
print(OUT.read_text())
