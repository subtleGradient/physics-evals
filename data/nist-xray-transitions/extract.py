#!/usr/bin/env python3
"""Turn the saved NIST X-ray Transition Energies result pages into one CSV.

    python3 data/nist-xray-transitions/extract.py [uploads/07_nist-photon-cross-sections-xcom/xray-transition-energies]

Reads z<ZZZ>_<Sym>_all-transitions_eV.html (one page per element, Z = 10 to 100) and writes
transitions.csv next to this script.  No number is typed: every value is parsed from the page.
A printed value "74 970.11(17)" becomes 74970.11 with uncertainty 0.17 (the digits in
parentheses apply to the last printed digits).
Values are written as the page prints them (decimal strings), not as binary floats.
"""
import csv
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT = Path.home() / "Uploads/07_nist-photon-cross-sections-xcom/xray-transition-energies"
VALUE = re.compile(r"^(\d[\d ]*)(?:\.(\d+))?\((\d+)\)$")


def cell_text(cell):
    cell = re.sub(r"<sub>(.*?)</sub>", r"\1", cell, flags=re.S)
    cell = re.sub(r"<sup>.*?</sup>", "", cell, flags=re.S)
    cell = re.sub(r"<[^>]+>", "", cell)
    return html.unescape(cell).replace("\xa0", " ").strip()


def parse_value(text):
    """'74 970.11(17)' -> (74970.11, 0.17); '' -> (None, None)."""
    text = text.strip()
    if not text:
        return None, None
    match = VALUE.match(text)
    if not match:
        raise ValueError(f"unreadable value {text!r}")
    whole, decimals, unc = match.group(1).replace(" ", ""), match.group(2) or "", match.group(3)
    value = f"{whole}.{decimals}" if decimals else whole
    return value, f"{int(unc) * 10.0 ** (-len(decimals)):.{len(decimals)}f}"


def rows_of(page):
    body = page[page.index("<tbody>"):]
    for row in re.findall(r"<tr bgcolor=#[0-9A-F]{6}>(.*?)</tr>", body, flags=re.S):
        cells = [cell_text(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", row, flags=re.S)]
        # Layouts: [A,] transition, theory, direct, [combined, vapor,] blend, reference.  A leading mass
        # number appears for elements listed isotope by isotope; the combined and vapor columns are
        # absent from pages that have no such data.
        mass_number = cells.pop(0) if re.fullmatch(r"\d+", cells[0]) else ""
        if len(cells) == 5:
            cells = cells[:3] + ["", ""] + cells[3:]
        if len(cells) != 7:
            raise ValueError(f"row with {len(cells)} cells: {cells}")
        yield [mass_number] + cells


def main(source):
    out = []
    for path in sorted(source.glob("z*_all-transitions_eV.html")):
        z, symbol = re.match(r"z(\d+)_([A-Za-z]+)_", path.name).groups()
        for mass_number, transition, theory, direct, combined, vapor, blend, reference in rows_of(path.read_text(errors="replace")):
            theory_value, theory_unc = parse_value(theory)
            direct_value, direct_unc = parse_value(direct)
            combined_value, combined_unc = parse_value(combined)
            vapor_value, vapor_unc = parse_value(vapor)
            out.append([int(z), symbol, mass_number, transition.replace(" ", ""), theory_value, theory_unc, direct_value, direct_unc,
                        combined_value, combined_unc, vapor_value, vapor_unc, blend.replace(" ", ""), reference.replace(" ", "")])
    with open(HERE / "transitions.csv", "w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["z", "symbol", "mass_number", "transition", "theory_ev", "theory_unc_ev", "direct_ev", "direct_unc_ev",
                         "combined_ev", "combined_unc_ev", "vapor_ev", "vapor_unc_ev", "blend", "reference"])
        writer.writerows([["" if v is None else v for v in row] for row in out])
    print(f"{len(out)} transitions of {len({row[0] for row in out})} elements")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT)
