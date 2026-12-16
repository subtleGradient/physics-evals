#!/usr/bin/env python3
"""Look for every 'printed' string of valence.yaml on page 1 of the PDG 2026 listing it names (pdftotext -layout).

Usage: python3 check_valence.py [uploads root, default ~/Uploads].  Whitespace is collapsed before matching.
"""
import pathlib
import subprocess
import sys

import yaml

HERE = pathlib.Path(__file__).resolve().parent
LISTINGS = "10_pdg-reviews-hadron-spectroscopy/listings"


def main():
    root = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path.home() / "Uploads"
    states = yaml.safe_load((HERE / "valence.yaml").read_text(encoding="utf-8"))["states"]
    missing = count = 0
    for key, entry in states.items():
        text = subprocess.run(["pdftotext", "-layout", "-f", "1", "-l", "1", str(root / LISTINGS / entry["file"]), "-"],
                              capture_output=True, text=True, check=True).stdout
        page = " ".join(text.split())
        for string in entry["printed"]:
            ok = string in page
            missing += not ok
            count += 1
            print(("found    " if ok else "NOT FOUND"), f"{key}: {entry['file']}: {string}")
    print(f"{count - missing} of {count} printed strings found")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
