#!/usr/bin/env python3
"""Look for every number typed in typed.yaml as a string on the stated page of its PDF (pdftotext -layout).

Usage: python3 check_typed_numbers.py [uploads root, default ~/Uploads]
Every entry under 'values' names a source, a page of the PDF and the strings as printed there.  A string match is
necessary, not sufficient: it shows the digits are on the page, not that they are in the right place.  Whitespace is
collapsed before matching; nothing else is normalised.
"""
import pathlib
import subprocess
import sys

import yaml

HERE = pathlib.Path(__file__).resolve().parent


def main():
    root = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path.home() / "Uploads"
    typed = yaml.safe_load((HERE / "typed.yaml").read_text())
    pages, missing, count = {}, 0, 0
    for key, entry in typed["values"].items():
        source = typed["sources"][entry["source"]]
        where = (source["file"], int(entry["page"]))
        if where not in pages:
            text = subprocess.run(["pdftotext", "-layout", "-f", str(where[1]), "-l", str(where[1]), str(root / where[0]), "-"],
                                  capture_output=True, text=True, check=True).stdout
            pages[where] = " ".join(text.split())
        for string in entry["printed"]:
            ok = string in pages[where]
            missing += not ok
            count += 1
            print(("found    " if ok else "NOT FOUND"), f"{key}: {entry['source']} p.{where[1]}: {string}")
    print(f"{count - missing} of {count} printed strings found")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
