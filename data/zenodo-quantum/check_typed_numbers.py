#!/usr/bin/env python3
"""Find every printed string of the typed-number files of this directory in the text of its source PDF.

    python3 data/zenodo-quantum/check_typed_numbers.py        (needs pdftotext and the owner's uploads)

Exit status 1 if a string is missing or its digits are not inside the printed string.
"""
import os
import pathlib
import re
import subprocess
import sys

import yaml

HERE = pathlib.Path(__file__).resolve().parent
UPLOADS = pathlib.Path(os.environ.get("PE_UPLOADS", pathlib.Path.home() / "Uploads"))


def squeeze(text):
    return re.sub(r"\s+", " ", text)


def main():
    failures = 0
    for path in sorted(HERE.glob("*.yaml")):
        for block, doc in yaml.safe_load(path.read_text(encoding="utf-8")).items():
            pdf = UPLOADS / doc["pdf"]
            text = squeeze(subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True, check=True).stdout)
            layout = squeeze(subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout)
            for name, entry in doc["numbers"].items():
                printed = squeeze(entry["printed"])
                found = printed in text or printed in layout
                digits_ok = str(entry["digits"]) in printed
                print(f"{'ok  ' if found and digits_ok else 'FAIL'} {path.name}:{block}.{name}: '{printed}'")
                failures += not (found and digits_ok)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
