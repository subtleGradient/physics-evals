"""Shared by the optical evals of the matter pack: tables of the refractiveindex.info database.

A database file is YAML with REFERENCES, COMMENTS and DATA; a 'tabulated nk' block is lines of
'wavelength_um n k' as the source printed them.  Nothing is interpolated or smoothed here.
"""
import math

import yaml

ROOT = "refractiveindex-info"


def last_digit(text):
    """One unit of the last printed digit of a number as the table prints it ('1.28' -> 0.01)."""
    mantissa, _, exponent = text.lower().partition("e")
    decimals = len(mantissa.partition(".")[2])
    return 10.0 ** ((int(exponent) if exponent else 0) - decimals)


def rounding_sigma(text):
    return last_digit(text) / math.sqrt(12.0)


def read_nk(ctx, relative):
    """Rows of the first 'tabulated nk' block, as printed strings, sorted by decreasing wavelength
    (increasing photon energy): [(wavelength_um, n, k), ...], plus the file's REFERENCES and COMMENTS."""
    with open(ctx.data(f"{ROOT}/{relative}"), encoding="utf-8") as handle:
        document = yaml.safe_load(handle)
    block = next(entry for entry in document["DATA"] if entry["type"] == "tabulated nk")
    rows = [tuple(line.split()) for line in block["data"].strip().splitlines()]
    assert all(len(row) == 3 for row in rows), relative
    rows.sort(key=lambda row: -float(row[0]))
    return rows, (document.get("REFERENCES") or "").strip(), (document.get("COMMENTS") or "").strip()
