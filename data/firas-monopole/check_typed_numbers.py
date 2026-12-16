"""Consistency of the transcription of Fixsen et al. 1996, Table 4, with numbers printed in the text.

p.23: with the Galaxy and the temperature fitted and no distortion, "the formal chi2 per degree of freedom = 46/40".
The table prints residuals as integers, so the sum of (residual/uncertainty)^2 can differ by about one unit.
p.23: "the weighted rms deviation ... is 50 ppm of the peak brightness"; Fig. 3 caption: the peak is "approximately 400 MJy/sr".
Run: python3 data/firas-monopole/check_typed_numbers.py
"""
import csv
import math
from pathlib import Path

lines = [line for line in (Path(__file__).parent / "fixsen1996_table4.csv").read_text().splitlines() if not line.startswith("#")]
rows = [{key: float(value) for key, value in row.items()} for row in csv.DictReader(lines)]
assert len(rows) == 43
steps = [b["frequency_per_cm"] - a["frequency_per_cm"] for a, b in zip(rows, rows[1:])]
assert all(0.44 < step < 0.47 for step in steps), steps          # evenly spaced channels: a dropped or doubled row would show
chi2 = sum((r["residual_kjy_sr"] / r["uncertainty_kjy_sr"]) ** 2 for r in rows)
weights = sum(1.0 / r["uncertainty_kjy_sr"] ** 2 for r in rows)
rms = math.sqrt(chi2 / weights)
print(f"43 rows; chi2 = {chi2:.1f} (printed 46); weighted rms = {rms:.1f} kJy/sr = {rms / 400e3 * 1e6:.0f} ppm of 400 MJy/sr (printed 50 ppm)")
raise SystemExit(0 if abs(chi2 - 46) < 2.0 and 35 < rms / 400e3 * 1e6 < 60 else 1)
