#!/usr/bin/env python3
"""Mechanical check of the typed files against the PDFs: is each typed number printed on the page it cites?

    python3 data/pdg-2026-typed/check_typed.py        (needs pdftotext and the owner's upload)

Prints one line per number, 'ok' or 'MISS'.  It is a guard against a wrong page or a slipped digit,
not a second reader: a short number such as 25 can match by accident, and an error printed in the
compact form 12.4(1) is reported as MISS for the typed 0.1 (three such lines are expected, all in
g2_review.yaml: hvp_nnlo.error, electroweak.error, electroweak_one_loop.error).  It also recomputes
the sha256 of every listing cited in glueball_candidates.yaml.
"""
import hashlib
import os
import re
import subprocess
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
UPLOADS = Path(os.environ.get("PE_UPLOADS", str(Path.home() / "Uploads")))
_pages = {}


def page(relative, number):
    key = (relative, number)
    if key not in _pages:
        _pages[key] = subprocess.run(["pdftotext", "-layout", "-f", str(number), "-l", str(number), str(UPLOADS / relative), "-"],
                                     capture_output=True, text=True).stdout
    return _pages[key]


def check(relative, number, value, label):
    squeezed = re.sub(r"\s+", "", page(relative, number))
    forms = {str(value)}
    if isinstance(value, float):
        forms |= {("%f" % value).rstrip("0").rstrip("."), *("%.*f" % (digits, value) for digits in range(1, 9))}
        if value == int(value):
            forms.add(str(int(value)))
    print("ok  " if any(form in squeezed for form in forms) else "MISS", label, value, f"p. {number}")


def main():
    muon = yaml.safe_load((HERE / "muon_listing.yaml").read_text(encoding="utf-8"))
    for key, row in muon["values"].items():
        for field in ("value", "error", "error_plus", "error_minus"):
            if field in row:
                check(muon["source"]["file"], row["page"], row[field], f"{key}.{field}")
    g2 = yaml.safe_load((HERE / "g2_review.yaml").read_text(encoding="utf-8"))
    for key, row in {**g2["values"], **g2["qed_coefficients"]}.items():
        if row["value"] is None:
            continue
        check(g2["source"]["file"], row["page"], abs(row["value"]), f"{key}.value")
        if "error" in row:
            check(g2["source"]["file"], row["page"], row["error"], f"{key}.error")
    glue = yaml.safe_load((HERE / "glueball_candidates.yaml").read_text(encoding="utf-8"))
    directory = glue["source_directory"]
    states = [state for block in glue["candidates"].values() for state in block["states"]] + glue["not_used"]
    for state in states:
        relative = f"{directory}/{state['file']}"
        for field in ("mass_mev", "error_plus", "error_minus"):
            check(relative, state["page"], state[field], f"{state['name']}.{field}")
        digest = hashlib.sha256((UPLOADS / relative).read_bytes()).hexdigest()
        print("ok  " if digest == state["sha256"] else "MISS", f"{state['name']}.sha256")
    printed = glue["lattice_predictions_printed_in_the_reviews"]
    quenched, recent = printed["quenched_scalar"], printed["most_recent"]
    check(f"{directory}/{quenched['file']}", quenched["page"], quenched["mass_mev"], "lattice quenched scalar")
    for name in ("scalar", "tensor", "pseudoscalar"):
        for field in ("mass_mev", "error"):
            check(f"{directory}/{recent['file']}", recent["page"], recent[name][field], f"lattice {name}.{field}")


if __name__ == "__main__":
    main()
