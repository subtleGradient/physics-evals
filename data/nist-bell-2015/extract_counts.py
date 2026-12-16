#!/usr/bin/env python3
"""Write counts.csv from the NIST analyst's spreadsheets (needs openpyxl; not needed to run the eval).

    python3 data/nist-bell-2015/extract_counts.py [uploads root, default ~/Uploads]

Source: <uploads>/16_nist-loophole-free-bell-data/Peters_Data_Calculations/Diagnostic_Statistics/*.xlsx
One sheet per aggregate of Pockels-cell pulses; row 1 of a sheet holds sixteen integers, four per
setting pair in the order ab, ab', a'b, a'b' (labelled so in row 3 of the sheet), and within a pair in
the order (Alice click, Bob click), (Alice click, Bob none), (Alice none, Bob click), (none, none).
The order within a pair is not labelled in the sheet; it is inferred from the sheet's own formulas
(Alice's success probability at a is computed as (col A + col B)/(cols A..D), Bob's as (A + C)/(A..D)).

Sheet names index the pulses from 0: sheet '34567' is the paper's "pulses 4 through 8" (five pulses,
centred on the paper's pulse 6 = sheet '5').  Check: the one-, three-, five- and seven-pulse stopping
counts of the paper's Table I (2376, 7211, 12127, 16979) are the 'cut pts' of the run ClassicalRNGXOR_3
in The_Rate_Estimates_File.xlsx, which identifies that run as the published one.
"""
import csv
import hashlib
import sys
from pathlib import Path

import openpyxl

RUNS = [  # (run id, spreadsheet, what the file names say)
    ("02_54", "02-54.xlsx", "2015-09-18 02:54 run4.afterTimingfix2"),
    ("03_43", "03-43.xlsx", "2015-09-18 03:43 run4.afterTimingfix2_afterfixingModeLocking"),
    ("19_45", "19-45.xlsx", "2015-09-18 19:45 run.nolightconeshift"),
    ("xor_1", "Classical_XOR_1.xlsx", "2015-09-18 23:55 run.ClassicalRNGXOR"),
    ("xor_2", "Classical_XOR_2.xlsx", "2015-09-19 00:25 run.ClassicalRNGXOR_2"),
    ("xor_3", "Diagnostics_-_Classical_XOR_3.xlsx", "2015-09-19 02:31 run.ClassicalRNGXOR_3 (the published data set)"),
]
SHEETS = {"5": 1, "456": 3, "34567": 5, "2345678": 7, "123456789": 9}
COLUMNS = [f"n_{pair}_{outcome}" for pair in ("ab", "abp", "apb", "apbp") for outcome in ("pp", "p0", "0p", "00")]


def main():
    uploads = Path(sys.argv[1] if len(sys.argv) > 1 else Path.home() / "Uploads")
    base = uploads / "16_nist-loophole-free-bell-data" / "Peters_Data_Calculations" / "Diagnostic_Statistics"
    here = Path(__file__).resolve().parent
    with open(here / "counts.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["run", "pulses", "sheet"] + COLUMNS + ["source_file", "source_sha256", "run_label"])
        for run, name, label in RUNS:
            path = base / name
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            book = openpyxl.load_workbook(path, data_only=True)
            for sheet, pulses in SHEETS.items():
                row = [cell for cell in next(book[sheet].iter_rows(min_row=1, max_row=1, values_only=True))][:16]
                labels = [cell for cell in next(book[sheet].iter_rows(min_row=3, max_row=3, values_only=True))]
                assert [labels[2], labels[6], labels[10], labels[14]] == ["ab", "ab'", "a'b", "a'b'"], labels
                assert all(isinstance(value, int) for value in row), row
                writer.writerow([run, pulses, sheet] + row + [name, digest, label])
    print("wrote", here / "counts.csv")


if __name__ == "__main__":
    main()
