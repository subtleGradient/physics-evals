"""Extract alpha_s(Q) from the HEPData record of ATLAS, JHEP 07 (2023) 085 (INSPIRE 2625697).

Run from anywhere:  python3 extract.py
Reads   ~/Uploads/26_hepdata-extra-2/ins2625697_ATLAS_TEEC_13TeV_alphas_running.zip, member table_mmht_teec.yaml
Writes  data/alphas_q.csv
Nothing is typed: every number in the output comes from the YAML member.
"""
import io
import zipfile
from pathlib import Path

import yaml

SRC = Path.home() / "Uploads/26_hepdata-extra-2/ins2625697_ATLAS_TEEC_13TeV_alphas_running.zip"
MEMBER = "table_mmht_teec.yaml"
OUT = Path(__file__).resolve().parent / "data" / "alphas_q.csv"

table = yaml.safe_load(zipfile.ZipFile(SRC).read(MEMBER))
q = [row["low"] for row in table["independent_variables"][0]["values"]]
labels = ["sys,exp", "sys,scale variation", "sys,PDF parametrization", "sys,non-pQCD tuning", "sys,modelling"]
lines = ["# ATLAS TEEC 13 TeV, alpha_s(Q), MMHT 2014 PDF (the paper's nominal).  Source: " + SRC.name + " : " + MEMBER,
         "# columns: Q_GeV, alpha_s, exp, scale_plus, scale_minus, pdf, nonpert, modelling  (absolute uncertainties)",
         "Q_GeV,alpha_s,exp,scale_plus,scale_minus,pdf,nonpert,modelling"]
for qi, row in zip(q, table["dependent_variables"][0]["values"]):
    err = {e["label"]: e for e in row["errors"]}
    assert list(err) == labels, list(err)
    scale = err["sys,scale variation"]["asymerror"]
    lines.append(",".join(str(x) for x in [
        qi, row["value"], err["sys,exp"]["symerror"], abs(float(scale["plus"])), abs(float(scale["minus"])),
        err["sys,PDF parametrization"]["symerror"], err["sys,non-pQCD tuning"]["symerror"],
        err["sys,modelling"]["symerror"]]))
OUT.parent.mkdir(exist_ok=True)
OUT.write_text("\n".join(lines) + "\n")
print(OUT.read_text())
