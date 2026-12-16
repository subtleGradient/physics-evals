#!/usr/bin/env python3
"""Turn the saved NIST XCOM result pages (one per element) and Table 1 of the NIST X-ray mass
attenuation tables (Z/A) into two CSV files next to this script.

    python3 data/nist-xcom/extract.py [uploads/07_nist-photon-cross-sections-xcom]

No number is typed: every value is parsed from the pages and written as printed.
"""
import csv
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT = Path.home() / "Uploads/07_nist-photon-cross-sections-xcom"
NUMBER = r"\d\.\d{3}E[+-]\d{2}"
ROW = re.compile(r"^\s*(?:(\d+)\s+([KLMNOP]\d?)\s+)?(" + r")\s+(".join([NUMBER] * 8) + r")\s*$")
COLUMNS = ["coherent", "incoherent", "photoelectric", "pair_nuclear", "pair_electron", "total_with_coherent",
           "total_without_coherent"]


def plain(page):
    page = re.sub(r"<script.*?</script>", "", page, flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", " ", page)).replace("\xa0", " ")


def main(source):
    rows = []
    for path in sorted((source / "xcom").glob("element_*_cm2-per-g.html")):
        z, symbol = re.match(r"element_(\d+)_([A-Za-z]+)_", path.name).groups()
        for line in plain(path.read_text(errors="replace")).splitlines():
            match = ROW.match(line)
            if match:
                rows.append([int(z), symbol, match.group(2) or ""] + list(match.groups()[2:]))
    with open(HERE / "xcom_elements.csv", "w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["z", "symbol", "edge", "energy_mev"] + [f"{name}_cm2_g" for name in COLUMNS])
        writer.writerows(rows)
    table = plain((source / "xray-mass-attenuation/tab1.html").read_text(errors="replace"))
    ratios = re.findall(r"^\s*(\d+)\s+([A-Z][a-z]?)\s+([A-Za-z, ]+?)\s+(0\.\d{5})\s+([\d.]+)\s+(" + NUMBER + r")\s*$", table, flags=re.M)
    with open(HERE / "z_over_a.csv", "w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["z", "symbol", "name", "z_over_a_mol_per_g", "mean_excitation_energy_ev", "density_g_cm3"])
        writer.writerows([[z, symbol, name.strip(), ratio, excitation, density] for z, symbol, name, ratio, excitation, density in ratios])
    print(f"{len(rows)} rows of {len({r[0] for r in rows})} elements; Z/A for {len(ratios)} elements")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT)
