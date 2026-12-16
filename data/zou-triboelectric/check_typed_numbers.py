#!/usr/bin/env python3
"""Check zou2020_table_s2.yaml against the paper's supplementary PDF, its full text and its spreadsheet,
and zou2019_conditions.yaml against the full text of the 2019 paper.

    python3 data/zou-triboelectric/check_typed_numbers.py

For every cell: (1) 'printed' is rebuilt from lo, hi and the reference marks; (2) it is found in the
pdftotext output of the supplementary PDF on the line that names the material (or, for names that wrap
over several lines, within the table); (3) it agrees with the cell of the source-data spreadsheet
(zou2020_figure4_cells.csv), where text cells are clean and numeric cells have the mark fused on.
Exit status 1 if anything is missing.
"""
import csv
import os
import re
import subprocess
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
UPLOADS = Path(os.environ.get("PE_UPLOADS", str(Path.home() / "Uploads"))) / "14_europepmc-triboelectric-series-data" / "2020_Zou_triboelectric-series-inorganic"
PDF = UPLOADS / "PMC7190865_supplementary" / "41467_2020_15926_MOESM1_ESM.pdf"
XML = UPLOADS / "PMC7190865_fulltext.xml"
XML_2019 = UPLOADS.parent / "2019_Zou_quantifying-triboelectric-series" / "PMC6441076_fulltext.xml"


def squeeze(text):
    return re.sub(r"\s+", "", text)


def rebuilt(cell):
    """The cell as pdftotext prints it, from the typed parts, ignoring spaces and the kind of dash."""
    lo, hi, notes = cell["lo"], cell["hi"], cell["notes"]
    if lo == hi:
        return [lo + notes[0]]
    if len(notes) == 2:
        return [f"{lo}{notes[0]}-{hi}{notes[1]}"]
    return [f"{lo}-{hi}{notes[0]}", f"Btip{lo},Ntip{hi}{notes[0]}"]


def main():
    table = yaml.safe_load((HERE / "zou2020_table_s2.yaml").read_text(encoding="utf-8"))
    pdf_text = subprocess.run(["pdftotext", "-layout", str(PDF), "-"], capture_output=True, text=True, check=True).stdout
    start = pdf_text.index("Supplementary Table 2. The work functions")
    lines = pdf_text[start:pdf_text.index("Supplementary References")].splitlines()
    sheet = {row["material"]: row for row in csv.DictReader(open(HERE / "zou2020_figure4_cells.csv", encoding="utf-8"))
             if row["work_function_cell"] != "0.24"}
    problems, checked = [], 0
    for entry in table["materials"]:
        name = entry["material"]
        short = name.split()[-2] if " " in name and "Quartz" in name else name     # the quartz glass name wraps
        for column, key in (("work_function_ev", "work_function_cell"), ("dielectric_constant", "dielectric_constant_cell")):
            cell = entry[column]
            if cell is None:
                if sheet[name][key] not in ("", "—"):
                    problems.append(f"{name} {column}: typed as absent, spreadsheet has {sheet[name][key]!r}")
                continue
            checked += 1
            printed = squeeze(cell["printed"]).replace("–", "-")
            if printed not in [squeeze(option) for option in rebuilt(cell)]:
                problems.append(f"{name} {column}: printed {cell['printed']!r} is not lo/hi/notes {rebuilt(cell)}")
            candidates = [line for line in lines if squeeze(line).replace("–", "-").startswith(squeeze(short)) or short == "Quartz"]
            if "Quartz" in name:
                candidates = lines
            if not any(printed in squeeze(line).replace("–", "-") for line in candidates):
                problems.append(f"{name} {column}: {cell['printed']!r} not found on the material's line of the PDF text")
            in_sheet = squeeze(sheet[name][key]).replace("–", "-")
            clean = f"{cell['lo']}-{cell['hi']}" if cell["lo"] != cell["hi"] else cell["lo"]
            fused = printed.replace(",", "") if "," in cell["notes"][0] else printed
            same_number = False
            try:
                same_number = float(in_sheet) in (float(cell["lo"] + cell["notes"][0]), float(cell["lo"]))
            except ValueError:
                pass
            if not (same_number or in_sheet in (clean, printed, fused, f"Btip{cell['lo']},Ntip{cell['hi']}")):
                problems.append(f"{name} {column}: spreadsheet cell {sheet[name][key]!r} does not match {clean!r}")
    xml = XML.read_text(encoding="utf-8")
    for label, item in (("mercury work function", table["reference_metal"]["work_function_ev"]),
                        ("humidity", table["conditions"]["relative_humidity_percent"])):
        checked += 1
        if item["printed"] not in xml:
            problems.append(f"{label}: {item['printed']!r} not in the full text")
    if not re.search(r"fixed at 20\s", re.sub(r"<[^>]+>", " ", xml)):
        problems.append("temperature: 'fixed at 20' not in the full text")
    text_2019 = " ".join(re.sub(r"<[^>]+>", "", XML_2019.read_text(encoding="utf-8")).replace("\xa0", " ").split())
    for label, item in yaml.safe_load((HERE / "zou2019_conditions.yaml").read_text(encoding="utf-8")).items():
        if isinstance(item, dict):
            checked += 1
            if item["printed"] not in text_2019:
                problems.append(f"2019 {label}: {item['printed']!r} not in the full text")
            if item["value"] not in item["printed"] and not (label == "samples_per_material" and "three" in item["printed"]):
                problems.append(f"2019 {label}: value {item['value']!r} is not part of {item['printed']!r}")
    print(f"{checked} typed cells checked against {PDF.name}, {XML.name} and the spreadsheet")
    for problem in problems:
        print("MISSING:", problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
