#!/usr/bin/env python3
"""Check that every number in table1.yaml appears in the text of the NuFIT 6.0 PDF (pdftotext -layout)."""
import os
import subprocess
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
uploads = Path(os.environ.get("PE_UPLOADS", Path.home() / "Uploads"))
pdf = next(uploads.glob("*/2410.05380_NuFIT-6.0-neutrino-global-fit.pdf"), None)
if pdf is None:
    sys.exit("PDF not found under the uploads")
text = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
table = yaml.safe_load((HERE / "table1.yaml").read_text())["normal_ordering_ic24_sk"]
missing = []
for name, entry in table.items():
    for key in ("value", "plus", "minus"):
        if str(entry[key]) not in text:
            missing.append(f"{name}.{key} = {entry[key]}")
print(f"{sum(3 for _ in table) - len(missing)} of {sum(3 for _ in table)} numbers found in the PDF text")
if missing:
    sys.exit("missing: " + ", ".join(missing))
