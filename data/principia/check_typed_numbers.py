#!/usr/bin/env python3
"""Look for every number typed into data/principia/*.yaml in the stated lines of the source file.

Needs the upload (PE_UPLOADS or ~/Uploads).  Exit status 1 if a number is not found.
"""
import os
import re
import sys
from pathlib import Path

SOURCE = "19_gutenberg-history-of-physics-books/Newton_Newton-s-Principia_pg76404.htm"
# (first line, last line, strings that must each occur there after tags are removed and TeX fractions kept)
CHECKS = [
    (20154, 20161, ["1d. 18h.", "27'. 34''", "3d. 13h.", "13'  42''", "7d. 3h. 42'  36''", "16d. 16h. 32'  9''"]),
    (20168, 20207, ["5\\tfrac{2}{3}", "8\\tfrac{2}{3}", "14", "24\\tfrac{2}{3}", "5,52", "8,78", "13,47", "24,72",
                    "14\\tfrac{23}{60}", "25\\tfrac{3}{10}", "5,667", "9,017", "14,384", "25,299"]),
    (20190, 20195, ["5", "8", "13", "23"]),
    (20212, 20222, ["8' 16''", "4' 42''"]),
    (20260, 20268, ["1d.  21h.  18' 27''", "2d.  17h.  41' 22''", "4d.  12h.  25' 12''", "15d.  22h.  41' 14''", "79d.  7h.   48' 00''"]),
    (20272, 20290, ["1\\tfrac{19}{20}", "2\\tfrac{1}{2}", "3\\tfrac{1}{2}", "8", "24", "1,93", "2,47", "3,45", "23,35"]),
    (20361, 20381, ["10759,275", "4332,514", "686,9785", "365,2565", "224,6176", "87,9692"]),
    (20386, 20436, ["951000", "519650", "152350", "954198", "522520", "954006", "520096", "152369",
                    "100000", "72400", "38806", "72398", "38585", "72333", "38710"]),
    (20584, 20600, ["59", "60", "60\\tfrac{1}{3}", "60\\tfrac{2}{5}", "56\\tfrac{1}{2}", "60\\tfrac{1}{2}", "27d. 7h. 43'", "123249600"]),
    (20608, 20629, ["15 feet, 1 inch, and 1 line", "\\tfrac{4}{9}", "3 Paris feet, and 8 lines", "\\tfrac{1}{2}", "15 Paris feet, 1 inch, 1", "\\tfrac{7}{9}"]),
    (19373, 19390, ["13\\tfrac{2}{3}", "30 inches", "1 to 870", "29725 feet", "39\\tfrac{1}{5}", "979 feet"]),
    (19417, 19429, ["1142 feet", "1070"]),
]


def clean(line):
    line = re.sub(r'<img[^>]*data-tex="([^"]*)"[^>]*>', r" \1 ", line)
    line = re.sub(r"<[^>]+>", "", line)
    return line.replace("&nbsp;", " ")


def main():
    root = Path(os.environ.get("PE_UPLOADS", Path.home() / "Uploads"))
    lines = (root / SOURCE).read_text(encoding="utf-8").split("\n")
    bad = 0
    for lo, hi, strings in CHECKS:
        text = " ".join(" ".join(clean(line).split()) for line in lines[lo - 1:hi])
        for s in strings:
            if " ".join(s.split()) not in text:
                print(f"NOT FOUND in lines {lo}-{hi}: {s!r}")
                bad += 1
    print("checked", sum(len(c[2]) for c in CHECKS), "strings;", bad, "not found")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
