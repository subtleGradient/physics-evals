"""Extract alpha_s(Q) from the HEPData record of ATLAS, Eur. Phys. J. C 77 (2017) 872 (INSPIRE 1609253).

Run from anywhere:  python3 extract.py
Reads   ~/Uploads/26_hepdata-extra-2/ins1609253_ATLAS_TEEC_8TeV_alphas_running.zip, member alphaQ_teec.yaml
Writes  data/alphas_q.csv
Nothing is typed: every number in the output comes from the YAML member.
"""
import zipfile
from pathlib import Path

import yaml

SRC = Path.home() / "Uploads/26_hepdata-extra-2/ins1609253_ATLAS_TEEC_8TeV_alphas_running.zip"
MEMBER = "alphaQ_teec.yaml"
OUT = Path(__file__).resolve().parent / "data" / "alphas_q.csv"

table = yaml.safe_load(zipfile.ZipFile(SRC).read(MEMBER))
q = [0.5 * (row["low"] + row["high"]) for row in table["independent_variables"][0]["values"]]
lines = ["# ATLAS TEEC 8 TeV, alpha_s(Q) (HEPData 'Table 14', paper Table 3).  Source: " + SRC.name + " : " + MEMBER,
         "# Q is the centre of the +-0.01 GeV interval HEPData uses to encode a point value.",
         "# columns: Q_GeV, alpha_s, exp, scale_plus, scale_minus, pdf, nonpert  (absolute uncertainties)",
         "Q_GeV,alpha_s,exp,scale_plus,scale_minus,pdf,nonpert"]
for qi, row in zip(q, table["dependent_variables"][0]["values"]):
    err = {e["label"]: e for e in row["errors"]}
    assert list(err) == ["exp", "scale", "PDF", "NP"], list(err)
    scale = err["scale"]["asymerror"]
    lines.append(",".join(str(x) for x in [
        round(qi, 6), row["value"], err["exp"]["symerror"], abs(float(scale["plus"])), abs(float(scale["minus"])),
        err["PDF"]["symerror"], err["NP"]["symerror"]]))
OUT.parent.mkdir(exist_ok=True)
OUT.write_text("\n".join(lines) + "\n")
print(OUT.read_text())
