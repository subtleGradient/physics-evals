#!/usr/bin/env python3
"""Look for every number typed in table1.yaml as a string on page 8 of the PDF (pdftotext -layout).

Usage: python3 data/nufit-6.0/check_typed_numbers.py [path to the PDF]
A string match is necessary, not sufficient: it shows the digits are on the page, not that they are in the right row.
"""
import pathlib
import subprocess
import sys

import yaml

HERE = pathlib.Path(__file__).resolve().parent
DEFAULT = pathlib.Path.home() / "Uploads/38_reference-pdfs-4-invalidation-suite/2410.05380_NuFIT-6.0-neutrino-global-fit.pdf"
ROW_FORMAT = {"sin2_theta12": "{:.3f}", "sin2_theta23": "{:.3f}", "sin2_theta13": "{:.5f}", "dm2_21": "{:.2f}", "dm2_3l": "{:.3f}"}


def main():
    pdf = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT
    page = subprocess.run(["pdftotext", "-layout", "-f", "8", "-l", "8", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    table = yaml.safe_load((HERE / "table1.yaml").read_text())
    found = total = 0
    for variant, rows in table["variants"].items():
        for row, form in ROW_FORMAT.items():
            for value in rows[row]:
                total += 1
                text = form.format(value)
                ok = text in page
                found += ok
                if not ok:
                    print(f"NOT FOUND: {variant} {row} {text}")
    print(f"{found} of {total} typed numbers found as strings on PDF page 8")
    return 0 if found == total else 1


if __name__ == "__main__":
    sys.exit(main())
