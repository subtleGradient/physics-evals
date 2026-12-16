#!/usr/bin/env python3
"""Extract the two triboelectric tables from the publishers' source-data spreadsheets to CSV.

Run from the repository root:  python3 data/triboelectric-zou/extract.py [uploads root]
Needs openpyxl.  Nothing is typed by hand; the CSV files are the spreadsheets' cells, with ranges of the
form "a-b" split into two columns.  Re-running must reproduce the committed files byte for byte.
"""
import csv
import re
import sys
from pathlib import Path

import openpyxl

UPLOADS = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / "Uploads"
BASE = UPLOADS / "14_europepmc-triboelectric-series-data"
ZOU2019 = BASE / "2019_Zou_quantifying-triboelectric-series/PMC6441076_supplementary/41467_2019_9461_MOESM3_ESM.xlsx"
ZOU2020 = BASE / "2020_Zou_triboelectric-series-inorganic/PMC7190865_supplementary/41467_2020_15926_MOESM3_ESM/Source data/data of Figure 2-4.xlsx"
HERE = Path(__file__).parent


def clean(text):
    return re.sub(r"\s+", " ", str(text).replace("\xa0", " ")).strip()


def number_range(cell):
    """'3.95-4.7' -> (3.95, 4.7); 4.53 -> (4.53, 4.53); 'B tip 5.843,N tip 7.203' -> (5.843, 7.203); dash or empty -> None."""
    if cell is None:
        return None
    if isinstance(cell, (int, float)):
        return float(cell), float(cell)
    numbers = [float(x) for x in re.findall(r"\d+(?:\.\d+)?", clean(cell))]
    if not numbers:
        return None
    return min(numbers), max(numbers)


def zou2019():
    sheet = openpyxl.load_workbook(ZOU2019, data_only=True)["Figure 4 & Table 1"]
    rows = []
    for row in sheet.iter_rows(min_row=2, values_only=True):
        rank, name, abbreviation = row[0], row[1], row[2]
        if name is None or row[12] is None:
            continue
        starred = "*" in str(name)
        rows.append({
            "material": clean(name).rstrip("*").strip(), "abbreviation": clean(abbreviation) if abbreviation else "",
            "rank_in_sheet": rank if rank is not None else "", "strong_adhesion_to_mercury": int(starred),
            "charge_nc_sample1": row[3], "charge_nc_sample2": row[4], "charge_nc_sample3": row[5],
            "tecd_uc_m2": round(row[12], 4), "stdev_uc_m2": round(row[13], 4), "alpha": round(row[14], 4),
        })
    with open(HERE / "zou2019_series.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def zou2020():
    book = openpyxl.load_workbook(ZOU2020, data_only=True, read_only=True)
    properties = {}
    for row in book["Figure 4"].iter_rows(min_row=3, values_only=True):
        if row[1] is None or isinstance(row[2], (int, float)) and isinstance(row[3], str) and clean(row[1]) in properties:
            continue      # the sheet ends with a stray second CaTiO3 row that repeats the charge density and the work function one column to the right
        properties.setdefault(clean(row[1]), (number_range(row[2]), clean(row[3]) if row[3] is not None else ""))
    rows = []
    for row in book["Figure 3"].iter_rows(min_row=3, values_only=True):
        if row[1] is None:
            continue
        name = clean(row[1])
        work, dielectric = properties.get(name, (None, ""))
        rows.append({
            "material": name, "tecd_uc_m2": row[2], "stdev_uc_m2": row[3], "alpha": row[4],
            "work_function_low_ev": work[0] if work else "", "work_function_high_ev": work[1] if work else "",
            "dielectric_constant_as_printed": dielectric.replace("\u2013", "-"),
        })
    with open(HERE / "zou2020_inorganic.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


if __name__ == "__main__":
    print("zou2019_series.csv:", zou2019(), "materials")
    print("zou2020_inorganic.csv:", zou2020(), "materials")
