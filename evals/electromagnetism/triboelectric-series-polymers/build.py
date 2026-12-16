"""One case per material: the charge density left on a polymer (or leather, wood, paper) after contact with liquid mercury.

Source: the source-data spreadsheet of Zou et al. 2019 (Table 1 / Fig. 4), extracted by data/triboelectric-zou/extract.py.
PDMS is left out: the authors mark it as sticking to the mercury and say its value may be too low.

Error model (fixed before any theory was run, see README): the printed standard deviation of three samples
and 10 percent of the value, added in quadrature.  The 10 percent is ours.
"""
import csv
import math
import re

FLOOR_FRACTION = 0.10


def build(ctx):
    with open(ctx.data("triboelectric-zou/zou2019_series.csv"), newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    cases = []
    for row in rows:
        if row["strong_adhesion_to_mercury"] == "1":
            continue
        value, stdev = float(row["tecd_uc_m2"]), float(row["stdev_uc_m2"])
        name = row["material"]
        cases.append({
            "id": re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-"),
            "inputs": {"material": name, "counter_material": "mercury", "temperature_c": 20.0},
            "targets": {"charge_density_uc_m2": value},
            "sigma": {"charge_density_uc_m2": math.hypot(stdev, FLOOR_FRACTION * abs(value))},
            "meta": {"abbreviation": row["abbreviation"], "printed_stdev": stdev,
                     "charges_nc": [float(row[f"charge_nc_sample{i}"]) for i in (1, 2, 3)]},
        })
    probes = [{"inputs": {"material": name, "counter_material": "mercury", "temperature_c": 20.0}}
              for name in ("Polydimethylsiloxane", "Amber", "Sulfur")]
    return {"cases": cases, "probe_inputs": probes}
