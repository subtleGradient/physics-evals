#!/usr/bin/env python3
"""Check that the numbers in data/mdr_bounds.yaml are in the source PDFs.

Run: python3 check_sources.py
"""
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_tools"))
import pdfcheck  # noqa: E402

GWTC3 = "19_reference-pdfs-2/reference-pdfs-2/2112.06861.pdf"
GWTC1 = "19_reference-pdfs-2/reference-pdfs-2/1903.04467.pdf"
CHECKS = {
    "Table VII, row GWTC-3 (43 events)": r"GWTC-3 \(43 events\) 2\.42 1\.88 0\.89 86 0\.51 0\.19 91 1\.16 0\.32 96 3\.69 0\.93 98 "
                                         r"1\.16 2\.95 13 0\.66 2\.33 2 0\.45 1\.16 7 0\.30 0\.74 15",
    "Table VII, column scales": r"eV/c2 \] \[10−45 \] \[%\] \[10−38 \] \[%\] \[10−32 \] \[%\] \[10−26 \] \[%\] \[10−14 \] \[%\] "
                                r"\[10−8 \] \[%\] \[10−2 \] \[%\] \[104 \]",
    "Sec. VI: separate signs": r"we perform the sampling for Aα < 0 and Aα > 0 separately",
    "Sec. VI: method identical to GWTC-1 and GWTC-2": r"Our method is identical to the previous analyses performed",
}
CHECKS_GWTC1 = {"velocity used": r"at the particle velocity v p /c = pc/E = 1 − Aα E α−2 /2"}


def main():
    import re
    text = pdfcheck.text_of(GWTC3)
    # the two-column layout interleaves the other column; drop it line by line before matching
    left = "\n".join(line[:230] for line in text.splitlines())
    n = 0
    for label, pattern in CHECKS.items():
        flexible = re.sub(r"\s+", r"\\s+", pattern)
        assert re.search(flexible, left) or re.search(flexible, re.sub(r"\s+", " ", "\n".join(l[:66] for l in text.splitlines()))), label
        n += 1
    n += pdfcheck.require(GWTC1, CHECKS_GWTC1)
    d = yaml.safe_load((HERE / "data" / "mdr_bounds.yaml").read_text())
    row = [x for b in d["bounds"] for x in (b["bound_positive"], b["bound_negative"], b["q_gr_percent"])]
    assert row == [1.88, 0.89, 86, 0.51, 0.19, 91, 1.16, 0.32, 96, 3.69, 0.93, 98, 1.16, 2.95, 13, 0.66, 2.33, 2,
                   0.45, 1.16, 7, 0.30, 0.74, 15]
    print(f"{n} published statements found in the PDFs; data file matches Table VII")


if __name__ == "__main__":
    main()
