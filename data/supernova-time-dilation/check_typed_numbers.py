"""Consistency of the transcription of Blondin et al. 2008, Table 3, with numbers printed elsewhere in the paper.

Table 4 (p.9) prints chi-squared of the 35 aging rates against 1/(1+z) as 27.0 and against no time dilation
(aging rate 1) as 150.3, and for the 13 high-redshift objects 3.6 and 123.4, for the 22 low-redshift ones 23.4
and 26.9.  A mistyped aging rate or error would move these.  Run: python3 data/supernova-time-dilation/check_typed_numbers.py
"""
import csv
from pathlib import Path

PRINTED = {"all": (27.0, 150.3), "high": (3.6, 123.4), "low": (23.4, 26.9)}   # Table 4, p.9
TOLERANCE = 0.35   # the table rounds z and 1/(1+z) to three decimals; the largest difference found is 0.3

lines = [line for line in (Path(__file__).parent / "blondin2008_table3.csv").read_text().splitlines() if not line.startswith("#")]
rows = list(csv.DictReader(lines))
assert len(rows) == 35 and sum(row["sample"] == "high" for row in rows) == 13
ok = True
for sample, (printed_dilation, printed_none) in PRINTED.items():
    block = [row for row in rows if sample in ("all", row["sample"])]
    dilation = sum(((float(r["aging_rate"]) - float(r["inverse_one_plus_z"])) / float(r["aging_rate_sigma"])) ** 2 for r in block)
    none = sum(((float(r["aging_rate"]) - 1.0) / float(r["aging_rate_sigma"])) ** 2 for r in block)
    good = abs(dilation - printed_dilation) < TOLERANCE and abs(none - printed_none) < TOLERANCE
    ok = ok and good
    print(f"{sample:5s} chi2 against 1/(1+z): {dilation:7.2f} (printed {printed_dilation});  against 1: {none:7.2f} (printed {printed_none})  {'ok' if good else 'MISMATCH'}")
    for row in block:
        assert abs(1 / (1 + float(row["z"])) - float(row["inverse_one_plus_z"])) < 1.1e-3, row
raise SystemExit(0 if ok else 1)
