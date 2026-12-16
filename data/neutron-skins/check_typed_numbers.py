#!/usr/bin/env python3
"""Look for every number typed in prex_crex.yaml as a string on the stated page of its PDF (pdftotext -layout).

Usage: python3 data/neutron-skins/check_typed_numbers.py [directory holding the two PDFs]
A string match is necessary, not sufficient: it shows the digits are on the page, not that they are in the right place.
"""
import pathlib
import subprocess
import sys

DEFAULT = pathlib.Path.home() / "Uploads/35_reference-pdfs-3"
# (file, page of the PDF, strings that must be on it)
CHECKS = [
    ("2102.10767_PREX-II-Pb208-neutron-skin.pdf", 1, ["0.283 ± 0.071 fm"]),
    ("2102.10767_PREX-II-Pb208-neutron-skin.pdf", 5, ["0.283 ± 0.071 fm", "0.278 ± 0.078 (exp.) ± 0.012 (theo.) fm", "PREX-1 and -2 combined"]),
    ("2205.11593_CREX-Ca48-weak-form-factor.pdf", 1, ["0.121 ± 0.026 (exp) ± 0.024 (model) fm"]),
    ("2205.11593_CREX-Ca48-weak-form-factor.pdf", 5, ["0.121 ± 0.026 ± 0.024"]),
]


def main():
    directory = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT
    missing = 0
    for name, page, strings in CHECKS:
        text = subprocess.run(["pdftotext", "-layout", "-f", str(page), "-l", str(page), str(directory / name), "-"],
                              capture_output=True, text=True, check=True).stdout
        text = " ".join(text.split())
        for string in strings:
            ok = string in text
            missing += not ok
            print(("found    " if ok else "NOT FOUND"), f"{name} p.{page}: {string}")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
