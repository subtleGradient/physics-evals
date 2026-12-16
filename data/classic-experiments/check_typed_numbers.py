#!/usr/bin/env python3
"""Machine check of everything typed or copied into data/classic-experiments/*.yaml.

    python3 data/classic-experiments/check_typed_numbers.py      (needs pdftotext and the uploads root)

Every YAML file names its source under the uploads root (source_file) and how the text was obtained
(text: pdftotext-layout | pdftotext | ocr | html).  Every mapping in the file that has a key
'printed' claims that this exact string stands in the source; the script finds it there (runs of
white space squeezed to one blank, nothing else normalised) and fails if it is missing.  A mapping
may name another source with its own 'source_file' and 'text'.  Where a mapping also has 'value',
the value must be the number the printed string spells once the blanks inside digit groups, a
decimal comma and a leading point are read the obvious way ('6.672 6' is 6.6726, '0,9747' is 0.9747,
'.434' is 0.434).  An entry whose string is an OCR misreading of the page says so with 'ocr_misread'
and gives what the page shows under 'page_reads'; its value is then checked by a reader, not here.

This is a check on typing, not on reading: the same context wrote the file and the strings.  A second
reader compares them with the page (PROVENANCE.md says which pages were looked at as images).
"""
import html
import os
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
UPLOADS = Path(os.environ.get("PE_UPLOADS", Path.home() / "Uploads"))


def squeeze(text):
    return re.sub(r"\s+", " ", text).strip()


@lru_cache(maxsize=None)
def source_text(relative, how):
    path = UPLOADS / relative
    if not path.exists():
        raise SystemExit(f"source missing: {path} (set PE_UPLOADS)")
    if how in ("pdftotext-layout", "pdftotext"):
        command = ["pdftotext"] + (["-layout"] if how == "pdftotext-layout" else []) + [str(path), "-"]
        text = subprocess.run(command, capture_output=True, check=True).stdout.decode("utf-8", "replace")
    elif how == "ocr":
        text = path.read_text(encoding="utf-8", errors="replace")
    elif how == "html":
        text = path.read_text(encoding="utf-8", errors="replace")
        text = re.sub(r"(?s)<(script|style).*?</\1>", "", text)
        text = re.sub(r"</(p|tr|div|h\d|li|table)>", "\n", text)
        text = re.sub(r"</t[dh]>", " | ", text)
        text = html.unescape(re.sub(r"<[^>]+>", "", text))
    else:
        raise SystemExit(f"unknown text kind {how!r} for {relative}")
    return squeeze(text)


def spelled(printed):
    """The numbers a printed string spells: digit groups joined, decimal comma read as a point."""
    joined = re.sub(r"(?<=\d) (?=\d{1,3}(?:\D|$))", "", printed) if re.search(r"\d\.\d{3} \d", printed) else printed
    numbers = []
    for token in re.findall(r"[-−+]?\d*[.,]?\d+", joined):
        token = token.replace("−", "-").replace(",", ".")
        try:
            numbers.append(float(token))
        except ValueError:
            pass
    return numbers


def walk(node, inherited, found):
    if isinstance(node, dict):
        here = dict(inherited)
        for key in ("source_file", "text"):
            if key in node:
                here[key] = node[key]
        if "printed" in node:
            found.append((node, here))
        for value in node.values():
            walk(value, here, found)
    elif isinstance(node, list):
        for item in node:
            walk(item, inherited, found)


def main():
    checked, failures = 0, []
    for path in sorted(HERE.glob("*.yaml")):
        document = yaml.safe_load(path.read_text(encoding="utf-8"))
        found = []
        walk(document, {}, found)
        for node, source in found:
            strings = node["printed"] if isinstance(node["printed"], list) else [node["printed"]]
            text = source_text(source["source_file"], source["text"])
            for printed in strings:
                checked += 1
                if squeeze(str(printed)) not in text:
                    failures.append(f"{path.name}: not in {source['source_file']}: {printed!r}")
            if "value" in node and isinstance(node["value"], (int, float)) and "ocr_misread" not in node:
                numbers = [number for printed in strings for number in spelled(str(printed))]
                scale = node.get("printed_scale", 1.0)
                if not any(abs(number * scale - node["value"]) <= 1e-9 * max(1.0, abs(node["value"])) for number in numbers):
                    failures.append(f"{path.name}: value {node['value']} is not spelled by {strings!r}")
    for failure in failures:
        print("FAIL", failure)
    print(f"{checked - len([f for f in failures if 'not in' in f])} of {checked} printed strings found in their sources; "
          f"{len([f for f in failures if 'not spelled' in f])} values not spelled by their strings")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
