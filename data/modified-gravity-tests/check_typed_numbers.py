#!/usr/bin/env python3
"""Look for every number typed in the YAML files of this directory on the stated page of its source PDF.

    python3 data/modified-gravity-tests/check_typed_numbers.py [uploads root] [--locate]      (needs pdftotext)

Each entry carries 'printed' (the string as the PDF's text has it, whitespace collapsed), 'page' (of the PDF file)
and 'digits' (the characters of the value as printed).  The papers are set in two columns, so each page is
extracted twice, with and without 'pdftotext -layout', and the string has to be in one of the two.  The script fails
if a printed string is not on its page or if the digits are not inside the printed string; where the value is a
plain number and the digits a plain decimal it also checks that the two agree up to a power of ten.  A string match
is necessary, not sufficient: it shows the digits are on the page, not that they were read for the right quantity.
--locate prints the pages on which each string is found (used once, to fill in the page numbers).
"""
import math
import pathlib
import re
import subprocess
import sys

import yaml

HERE = pathlib.Path(__file__).resolve().parent
DEFAULT_ROOT = pathlib.Path.home() / "Uploads"
_PAGES = {}


def pages_of(pdf):
    if pdf not in _PAGES:
        both = []
        for flags in (["-layout"], []):
            text = subprocess.run(["pdftotext", *flags, str(pdf), "-"], capture_output=True, text=True, check=True).stdout
            both.append([" ".join(page.split()) for page in text.split("\f")])
        count = max(len(pages) for pages in both)
        _PAGES[pdf] = [" ## ".join(pages[i] for pages in both if i < len(pages)) for i in range(count)]
    return _PAGES[pdf]


def agrees(value, digits):
    """True if a plain decimal 'digits' is 'value' up to a power of ten (percent, x10^-7) and sign."""
    if not re.fullmatch(r"[0-9]+(\.[0-9]+)?", digits or "") or isinstance(value, (list, str, bool)):
        return True
    a, b = abs(float(value)), float(digits)
    if a == 0 or b == 0:
        return a == b
    ratio = a / b
    return abs(ratio / 10 ** round(math.log10(ratio)) - 1) < 1e-9


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    locate = "--locate" in sys.argv
    root = pathlib.Path(args[0]) if args else DEFAULT_ROOT
    bad = total = 0
    for path in sorted(HERE.glob("*.yaml")):
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        base = root / doc["root"]
        for block, body in doc.items():
            if not isinstance(body, dict) or "numbers" not in body:
                continue
            pages = pages_of(base / body["pdf"])
            for name, entry in body["numbers"].items():
                total += 1
                where = [i + 1 for i, text in enumerate(pages) if entry["printed"] in text]
                if locate:
                    print(f"{path.name}:{block}.{name}: pages {where}")
                problems = []
                if entry["page"] not in where:
                    problems.append(f"string not on p.{entry['page']}" + (f" (found on {where})" if where else ""))
                if entry.get("digits") and entry["digits"] not in entry["printed"]:
                    problems.append(f"digits {entry['digits']!r} not in the printed string")
                if not agrees(entry["value"], entry.get("digits")):
                    problems.append(f"value {entry['value']} does not agree with digits {entry.get('digits')!r}")
                if problems:
                    bad += 1
                    print(f"FAIL {path.name}:{block}.{name}: {'; '.join(problems)}")
    print(f"{total - bad} of {total} typed numbers found on their pages")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
