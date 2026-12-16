#!/usr/bin/env python3
"""Look for every number typed in the YAML files of this directory on the stated page of its source PDF.

    python3 data/tolman-surface-brightness/check_typed_numbers.py [uploads root]      (needs pdftotext)

Each entry carries 'printed' (the string as the PDF's text has it, whitespace collapsed), 'page' (of the PDF) and
'digits' (the characters of the value as printed).  The script fails if a printed string is not on its page or if the
digits are not inside the printed string.  Where the value is a plain number and the digits are a plain decimal, it
also checks that the two agree up to a power of ten or a percent sign (0.97 against "97").  A string match is
necessary, not sufficient: it shows the digits are on the page, not that they were read for the right quantity.
"""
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
        text = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
        _PAGES[pdf] = [" ".join(page.split()) for page in text.split("\f")]
    return _PAGES[pdf]


def agrees(value, digits):
    """True if a plain decimal 'digits' is 'value' up to a power of ten (percent, x10^-7) and sign."""
    if not re.fullmatch(r"[0-9]+(\.[0-9]+)?", digits or "") or isinstance(value, (list, str, bool)):
        return True
    a, b = abs(float(value)), float(digits)
    if a == 0 or b == 0:
        return a == b
    ratio = a / b
    power = round(__import__("math").log10(ratio))
    return abs(ratio / 10 ** power - 1) < 1e-9


def main():
    root = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_ROOT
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
                page = pages[entry["page"] - 1] if 0 < entry["page"] <= len(pages) else ""
                problems = []
                if entry["printed"] not in page:
                    elsewhere = [i + 1 for i, text in enumerate(pages) if entry["printed"] in text]
                    problems.append(f"string not on p.{entry['page']}" + (f" (found on {elsewhere})" if elsewhere else ""))
                if entry.get("digits") and entry["digits"] not in entry["printed"]:
                    problems.append(f"digits {entry['digits']!r} not in the printed string")
                if not agrees(entry["value"], entry.get("digits", "")):
                    problems.append(f"value {entry['value']} does not agree with digits {entry['digits']!r}")
                bad += bool(problems)
                print(("ok       " if not problems else "PROBLEM  "), f"{path.name}:{block}.{name} p.{entry['page']}: {entry['printed']!r}", "; ".join(problems))
    print(f"{total} typed numbers, {bad} with problems")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
