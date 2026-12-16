#!/usr/bin/env python3
"""Machine check of the numbers typed into this directory against the text of their sources.

    python3 data/hist-lawrence-cyclotron-patent/check_typed_numbers.py        (needs the uploads root; pdftotext for PDFs)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "hist-eras-common"))
import typed  # noqa: E402

sys.exit(typed.check_directory(Path(__file__).resolve().parent))
