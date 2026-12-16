"""Internal consistency of the numbers typed from Lubin & Sandage 2001 (arXiv:astro-ph/0106566).

1. Table 8: the tired-light change of log R must equal log10[ln(1+z)] - log10[2(1 - (1+z)^-1/2)/(1+z)]
   (the paper's Eq. 12 against the Mattig distance for q0 = 1/2).
2. The eval converts between geometries with  n(other) = n(q0 = 1/2) - k * (change of log R),  k = 3.1 per dex.
   The paper prints n for three other geometries; the rule must reproduce them to well within the errors.
3. Eq. 7 is the weighted mean over eta = 1.7 and 2.0 of Tables 5-7.
Run: python3 data/tolman-surface-brightness/check_typed_numbers.py
"""
import math
from pathlib import Path

import yaml

data = yaml.safe_load((Path(__file__).parent / "lubin_sandage2001.yaml").read_text())
ok = True
redshift = {name: z for band in data["bands"].values() for name, z in band["clusters"].items()}
for name, z in redshift.items():
    reference = 2.0 * (1.0 - (1.0 + z) ** -0.5) / (1.0 + z)
    computed = math.log10(math.log(1.0 + z) / reference)
    printed = data["delta_log_radius"][name]["tired_light"]
    good = abs(computed - printed) < 0.002
    ok = ok and good
    print(f"{name}: tired-light change of log R computed {computed:.3f}, printed {printed}  {'ok' if good else 'MISMATCH'}")
slope = data["slope_printed"]
for label, band in data["bands"].items():
    for geometry, key in (("q0_0", "n_q0_0"), ("q0_1", "n_q0_1"), ("tired_light", "n_tired_light_distance")):
        shift = sum(data["delta_log_radius"][name][geometry] for name in band["clusters"]) / len(band["clusters"])
        rule = band["n"] - slope * shift
        good = abs(rule - band[key]) < 0.13
        ok = ok and good
        print(f"band {label}, {geometry:11s}: rule gives {rule:.2f}, printed {band[key]}  (difference {rule - band[key]:+.2f})  {'ok' if good else 'MISMATCH'}")
    rows = [row for name, table in data["per_eta"].items() if name.endswith(f"({label})") for row in table if row[0] >= 1.7]
    weights = [1.0 / row[2] ** 2 for row in rows]
    mean = sum(w * row[1] for w, row in zip(weights, rows)) / sum(weights)
    good = abs(mean - band["n"]) < 0.04
    ok = ok and good
    print(f"band {label}: weighted mean of eta = 1.7, 2.0 is {mean:.2f}, Eq. 7 prints {band['n']}  {'ok' if good else 'MISMATCH'}")
raise SystemExit(0 if ok else 1)
