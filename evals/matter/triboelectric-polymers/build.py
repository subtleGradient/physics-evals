"""One case per material: the charge per area left on a sheet of a polymer, rubber, leather, wood
or paper after it has touched liquid mercury, measured by Zou et al. (2019) on three samples each.

The spreadsheet gives the charge density of each sample in nC/cm^2 and their mean and standard
deviation; one nC/cm^2 is ten uC/m^2.  The mean and the standard deviation are recomputed here
from the three samples and compared with the spreadsheet's own columns.

The theory is told the name of the material as the paper gives it (a chemical name, or the
catalogue description of a commercial sheet) and the conditions.  Nothing else is known about
these sheets; that is the point of the eval.
"""
import csv
import math
import re

import yaml

UC_M2_PER_NC_CM2 = 10.0        # 1 nC/cm^2 = 1e-9 C / 1e-4 m^2 = 1e-5 C/m^2 = 10 uC/m^2
CELSIUS_ZERO_K = 273.15

OFF_GRID = ["a polymer that was not measured", "polyoxymethylene foam", "waxed cotton"]


def case_id_of(material):
    return re.sub(r"[^a-z0-9]+", "-", material.lower()).strip("-")


def build(ctx):
    conditions = yaml.safe_load(open(ctx.data("zou-triboelectric/zou2019_conditions.yaml"), encoding="utf-8"))
    fixed = {"counter_material": "Hg (liquid)",
             "temperature_k": float(conditions["temperature_c"]["value"]) + CELSIUS_ZERO_K,
             "relative_humidity_percent": float(conditions["relative_humidity_percent"]["value"])}
    cases = []
    with open(ctx.data("zou-triboelectric/zou2019_polymers.csv"), encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            samples = [float(row[f"density_nc_cm2_sample{i}"]) for i in (1, 2, 3)]
            mean = sum(samples) / 3.0
            stdev = math.sqrt(sum((value - mean) ** 2 for value in samples) / 2.0)
            assert abs(mean - float(row["mean_density_nc_cm2"])) < 1e-9 and abs(stdev - float(row["stdev_nc_cm2"])) < 1e-9, row["material"]
            inputs = dict(fixed, material=row["material"].rstrip("*"))
            if row["abbreviation"]:
                inputs["abbreviation"] = row["abbreviation"]
            cases.append({
                "id": case_id_of(row["material"]),
                "inputs": inputs,
                "targets": {"charge_density_uc_m2": UC_M2_PER_NC_CM2 * mean},
                "sigma": {"charge_density_uc_m2": UC_M2_PER_NC_CM2 * stdev},
                "meta": {"rank_in_paper": row["rank_in_paper"], "charge_nc": [row[f"charge_nc_sample{i}"] for i in (1, 2, 3)]},
            })
    probes = [{"inputs": dict(fixed, material=name), "n": {"charge_density_uc_m2": 1}} for name in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
