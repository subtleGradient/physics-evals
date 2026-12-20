#!/usr/bin/env python3
"""The numbers this theory re-declares from theories/lambda-cdm (the row it extends) must equal lambda-cdm's.

    python3 theories/superfluid-dark-matter/derivations/check_borrowed_numbers.py

A borrowed module runs with the borrower's parameters, so the Lambda-CDM numbers that the borrowed halo mass
reads (Omega_m, H0 and the stellar-to-halo mass relation) are declared again in this theory's manifest.  This script exits
with an error if any of them has drifted from the owner's value.  Run from the repository root.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from harness import theory as theory_module  # noqa: E402

OWN = {"m_eV", "Lambda_meV", "a0_m_s2"}


def main():
    mine = {entry["name"]: entry["value"] for entry in theory_module.load_manifest("superfluid-dark-matter")["parameters"]}
    theirs = {entry["name"]: entry.get("value") for entry in theory_module.load_manifest("lambda-cdm")["parameters"]}
    bad = 0
    for name, value in mine.items():
        if name in OWN:
            continue
        same = name in theirs and float(theirs[name]) == float(value)
        bad += not same
        print(f"{'ok      ' if same else 'DIFFERS '} {name:24s} here {value!r:12}  lambda-cdm {theirs.get(name)!r}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
