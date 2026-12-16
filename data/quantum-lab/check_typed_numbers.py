#!/usr/bin/env python3
"""Machine check of the numbers typed into data/quantum-lab/*.yaml against their sources.

    python3 data/quantum-lab/check_typed_numbers.py        (needs pdftotext and the uploads root)

Every typed value is a mapping {value: ..., printed: "..."}.  'printed' is the string as it stands in the
text of the source: the OCR text supplied with the scans of the old journals, or pdftotext of an arXiv
PDF (with -layout where the file says 'layout: true').  The script finds each string in that text
(whitespace collapsed) and fails if one is missing.  It then checks that the digits of the value occur in
the printed string, so that a value cannot drift from its quotation.  Where the OCR garbled a number
('414' for 4.14, a lost subscript) the entry says 'ocr_garbled: true': the string is still searched, the
digit comparison is looser, and PROVENANCE.md says which page image was read instead.

It is not a substitute for a second reader: the same context wrote the YAML and the quotations.
"""
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from harness import paths  # noqa: E402

HERE = Path(__file__).resolve().parent
_TEXT = {}


def text_of(source, layout):
    key = (source, layout)
    if key not in _TEXT:
        file = paths.uploads_root() / source
        if file.suffix == ".txt":
            raw = file.read_text(encoding="utf-8", errors="replace")
        else:
            raw = subprocess.run(["pdftotext"] + (["-layout"] if layout else []) + [str(file), "-"],
                                 capture_output=True, text=True, check=True).stdout
        _TEXT[key] = re.sub(r"\s+", " ", raw)
    return _TEXT[key]


def digits(text):
    return re.sub(r"[^0-9]", "", str(text))


def significant(value):
    """Digits of a number without leading zeros, exponent and trailing zeros: 0.030 -> '3', 4.218e-15 -> '4218'."""
    mantissa = f"{value:.10e}".split("e")[0] if isinstance(value, float) else str(value)
    return digits(mantissa).strip("0") or "0"


def entries(node, source, layout, trail=()):
    """Yield (trail, source, layout, entry) for every mapping that has a 'printed' key."""
    if isinstance(node, dict):
        source = node.get("source_file", source)
        layout = node.get("layout", layout)
        if "printed" in node:
            yield trail, source, layout, node
        for key, item in node.items():
            yield from entries(item, source, layout, trail + (str(key),))
    elif isinstance(node, list):
        for index, item in enumerate(node):
            yield from entries(item, source, layout, trail + (str(index),))


def main():
    failures, count = [], 0
    for file in sorted(HERE.glob("*.yaml")):
        document = yaml.safe_load(file.read_text(encoding="utf-8"))
        for trail, source, layout, entry in entries(document, None, False):
            count += 1
            where = f"{file.name}: {'.'.join(trail)}"
            printed = re.sub(r"\s+", " ", entry["printed"])
            if printed not in text_of(source, layout):
                failures.append(f"{where}: {printed!r} not found in {source}")
                continue
            values = entry["value"] if isinstance(entry["value"], list) else [entry["value"]]
            for value in values:
                if isinstance(value, str) or entry.get("in_words"):
                    continue                 # a quotation in words ('zwei', 'I per cent'): found above, nothing to compare
                wanted = significant(value)
                have = digits(printed)
                if entry.get("ocr_garbled"):
                    wanted = wanted[:2]          # the first two figures must survive even in a garbled quotation
                if wanted not in have and wanted.rstrip("0") not in have.replace("0", ""):
                    failures.append(f"{where}: value {value} does not match the quotation {printed!r}")
    for failure in failures:
        print("FAIL", failure)
    print(f"{count - len(failures)} of {count} typed numbers found in their sources")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
