"""Check that numbers transcribed from a PDF are really there.

Each eval's build or check script lists, for every published number it uses, a regular expression
that must match the 'pdftotext -layout' rendering of the source PDF.  Whitespace in a pattern
matches any run of whitespace.  This does not extract the numbers (table layouts in PDFs are too
irregular for that); it makes a transcription error or a wrong file fail loudly.
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

UPLOADS = Path.home() / "Uploads"


def text_of(relative_pdf):
    path = UPLOADS / relative_pdf
    if not path.is_file():
        raise FileNotFoundError(path)
    return subprocess.run(["pdftotext", "-layout", str(path), "-"], check=True, capture_output=True,
                          text=True).stdout


def require(relative_pdf, patterns):
    """patterns: {label: regex}.  Raises AssertionError naming every label not found."""
    text = text_of(relative_pdf)
    missing = []
    for label, pattern in patterns.items():
        flexible = re.sub(r"\s+", r"\\s+", pattern.strip())
        if not re.search(flexible, text):
            missing.append(label)
    if missing:
        raise AssertionError(f"{relative_pdf}: not found in the PDF text: {missing}")
    return len(patterns)
