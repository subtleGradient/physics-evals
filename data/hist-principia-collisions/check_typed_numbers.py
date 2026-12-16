#!/usr/bin/env python3
"""Machine check of the numbers typed into this directory against the text of their source.

    python3 data/hist-principia-collisions/check_typed_numbers.py        (needs the uploads root)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "hist-eras-common"))
import typed  # noqa: E402

sys.exit(typed.check_directory(Path(__file__).resolve().parent))
