#!/usr/bin/env python3
"""Every eval directory of a pack must be named in the pack's README.md.  Exit 1 listing the missing.  No arguments."""
import pathlib
import sys

root = pathlib.Path(__file__).resolve().parent.parent / "evals"
missing = [f"{spec.parent.parent.name}/{spec.parent.name}" for spec in sorted(root.glob("*/*/eval.yaml"))
           if not (spec.parent.parent / "README.md").exists()
           or spec.parent.name not in (spec.parent.parent / "README.md").read_text(encoding="utf-8")]
print("\n".join(["pack README does not name:"] + missing) if missing else "every eval is named in its pack README")
sys.exit(1 if missing else 0)
