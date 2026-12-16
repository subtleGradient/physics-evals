#!/usr/bin/env python3
"""Copy the files this repository uses out of the refractiveindex.info database in the owner's uploads.

The database (M. N. Polyanskiy, https://refractiveindex.info, https://github.com/polyanskiy/refractiveindex.info-database)
is released under CC0 1.0.  Files are copied byte for byte; nothing is retyped.  Run from anywhere:

    python3 data/refractiveindex-info/vendor.py          # copy what is listed in FILES and print sha256

The list is the union of what the evals under evals/matter/ read; each eval.yaml records the sha256.
"""
import hashlib
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
UPLOADS = Path(os.environ.get("PE_UPLOADS", str(Path.home() / "Uploads")))
DATABASE = UPLOADS / "02_refractiveindex-info-optical-constants" / "refractiveindex.info-database" / "database" / "data"

JOHNSON_CHRISTY = ["Ag", "Au", "Cu", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Pd"]
ASPNES_STUDNA = ["Si", "Ge", "GaP", "GaAs", "GaSb", "InP", "InAs", "InSb"]
FILES = ([f"main/{metal}/nk/Johnson.yml" for metal in JOHNSON_CHRISTY]
         + [f"main/{crystal}/nk/Aspnes.yml" for crystal in ASPNES_STUDNA])
EXTRA = HERE / "extra_files.txt"        # one database path per line, added by later evals


def main():
    files = list(FILES)
    if EXTRA.exists():
        files += [line.strip() for line in EXTRA.read_text(encoding="utf-8").splitlines() if line.strip() and not line.startswith("#")]
    for relative in files:
        source, target = DATABASE / relative, HERE / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
        print(hashlib.sha256(target.read_bytes()).hexdigest(), relative)


if __name__ == "__main__":
    main()
