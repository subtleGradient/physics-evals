#!/usr/bin/env python3
"""Write the two tables of measured triboelectric charge densities as CSV, read from the source-data
spreadsheets of the two papers in the owner's uploads.  Nothing is retyped: every cell is written
with repr() of the value the spreadsheet holds.

    python3 data/zou-triboelectric/extract.py

  zou2019_polymers.csv     sheet 'Figure 4 & Table 1' of 41467_2019_9461_MOESM3_ESM.xlsx (Zou et al. 2019)
  zou2020_inorganic.csv    sheet 'Figure 3' of 'data of Figure 2-4.xlsx' (Zou et al. 2020)
  zou2020_figure4_cells.csv  sheet 'Figure 4' of the same file, kept only to document that its numbers
                             have the footnote marks of Supplementary Table 2 fused onto them (PROVENANCE.md)
"""
import csv
import hashlib
import os
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
UPLOADS = Path(os.environ.get("PE_UPLOADS", str(Path.home() / "Uploads"))) / "14_europepmc-triboelectric-series-data"
XLSX_2019 = UPLOADS / "2019_Zou_quantifying-triboelectric-series/PMC6441076_supplementary/41467_2019_9461_MOESM3_ESM.xlsx"
XLSX_2020 = UPLOADS / "2020_Zou_triboelectric-series-inorganic/PMC7190865_supplementary/41467_2020_15926_MOESM3_ESM/Source data/data of Figure 2-4.xlsx"


def text(value):
    if value is None:
        return ""
    if isinstance(value, str):
        return " ".join(value.replace("\xa0", " ").split())
    return repr(value)


def dump(sheet, path, header, first_row, columns):
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(header)
        for index, row in enumerate(sheet.iter_rows(values_only=True), start=1):
            if index < first_row or all(row[c] is None for c in columns):
                continue
            writer.writerow([text(row[c]) for c in columns])
    print(hashlib.sha256(path.read_bytes()).hexdigest(), path.name)


def main():
    for source in (XLSX_2019, XLSX_2020):
        print(hashlib.sha256(source.read_bytes()).hexdigest(), source.relative_to(UPLOADS.parent))
    book = openpyxl.load_workbook(XLSX_2019, data_only=True, read_only=True)
    dump(book["Figure 4 & Table 1"], HERE / "zou2019_polymers.csv",
         ["rank_in_paper", "material", "abbreviation", "charge_nc_sample1", "charge_nc_sample2", "charge_nc_sample3",
          "density_nc_cm2_sample1", "density_nc_cm2_sample2", "density_nc_cm2_sample3",
          "mean_density_nc_cm2", "stdev_nc_cm2"], 2, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    book = openpyxl.load_workbook(XLSX_2020, data_only=True, read_only=True)
    dump(book["Figure 3"], HERE / "zou2020_inorganic.csv",
         ["material", "mean_density_uc_m2", "stdev_uc_m2", "alpha"], 3, [1, 2, 3, 4])
    dump(book["Figure 4"], HERE / "zou2020_figure4_cells.csv",
         ["material", "work_function_cell", "dielectric_constant_cell"], 3, [1, 2, 3])


if __name__ == "__main__":
    main()
