"""One case per material: the charge per area left on a plate of an inorganic solid after it has
touched liquid mercury, measured by Zou et al. (2020) on at least three samples each.

Targets and their standard deviations are read from the paper's source-data spreadsheet
(data/zou-triboelectric/zou2020_inorganic.csv, written by extract.py).  The work functions and
dielectric constants given to the theory are the literature ranges the authors tabulated
(zou2020_table_s2.yaml, typed from the supplementary PDF and machine-checked).

Calibration.  A rule of thumb has a scale that nothing fixes.  Every case offers the measured
charge densities of the materials of the dev split that have a tabulated work function, the case
itself left out, so that a rule can set its scale; what a theory does with them is measured by
the harness.  The verdict to read is the one on the holdout split.
"""
import csv
import hashlib

import yaml

EVAL_ID = "matter/triboelectric-series"
HOLDOUT_FRACTION = 0.3            # the same number as holdout_fraction in eval.yaml
CELSIUS_ZERO_K = 273.15

# Questions without a measurement behind them: (name, work function lo and hi in eV, permittivity lo and hi)
OFF_GRID = [("a solid that was not measured", 4.0, 4.2, 10.0, 10.0),
            ("another", 5.6, 5.9, 40.0, 60.0)]


def split_of(case_id):
    """The harness's own dev/holdout assignment (harness/evalspec.py), repeated here to build the calibration."""
    digest = hashlib.sha256(f"{EVAL_ID}::{case_id}".encode()).digest()
    return "holdout" if int.from_bytes(digest[:4], "big") / 2**32 < HOLDOUT_FRACTION else "dev"


def case_id_of(material):
    return material.lower().replace(" ", "-")


def build(ctx):
    typed = yaml.safe_load(open(ctx.data("zou-triboelectric/zou2020_table_s2.yaml"), encoding="utf-8"))
    properties = {entry["material"]: entry for entry in typed["materials"]}
    mercury = float(typed["reference_metal"]["work_function_ev"]["printed"])
    temperature = float(typed["conditions"]["temperature_c"]["printed"]) + CELSIUS_ZERO_K
    humidity = float(typed["conditions"]["relative_humidity_percent"]["value"])
    with open(ctx.data("zou-triboelectric/zou2020_inorganic.csv"), encoding="utf-8", newline="") as handle:
        measured = list(csv.DictReader(handle))

    def inputs_of(material):
        inputs = {"material": material, "counter_material": "Hg (liquid)", "counter_work_function_ev": mercury,
                  "temperature_k": temperature, "relative_humidity_percent": humidity}
        entry = properties.get(material) or {}
        if entry.get("work_function_ev"):
            inputs["work_function_lo_ev"] = float(entry["work_function_ev"]["lo"])
            inputs["work_function_hi_ev"] = float(entry["work_function_ev"]["hi"])
        if entry.get("dielectric_constant"):
            inputs["relative_permittivity_lo"] = float(entry["dielectric_constant"]["lo"])
            inputs["relative_permittivity_hi"] = float(entry["dielectric_constant"]["hi"])
        return inputs

    rows = [(row["material"], inputs_of(row["material"]), float(row["mean_density_uc_m2"]), float(row["stdev_uc_m2"]))
            for row in measured]
    pool = [(material, inputs, mean, stdev) for material, inputs, mean, stdev in rows
            if split_of(case_id_of(material)) == "dev" and "work_function_lo_ev" in inputs]
    cases = []
    for material, inputs, mean, stdev in rows:
        others = [entry for entry in pool if entry[0] != material]
        calibration = {
            "inputs": {"material": [entry[0] for entry in others],
                       "counter_work_function_ev": mercury,
                       "work_function_lo_ev": [entry[1]["work_function_lo_ev"] for entry in others],
                       "work_function_hi_ev": [entry[1]["work_function_hi_ev"] for entry in others],
                       "relative_permittivity_lo": [entry[1]["relative_permittivity_lo"] for entry in others],
                       "relative_permittivity_hi": [entry[1]["relative_permittivity_hi"] for entry in others]},
            "targets": {"charge_density_uc_m2": [entry[2] for entry in others]},
            "sigma": {"charge_density_uc_m2": [entry[3] for entry in others]},
        }
        cases.append({
            "id": case_id_of(material),
            "inputs": inputs,
            "targets": {"charge_density_uc_m2": mean},
            "sigma": {"charge_density_uc_m2": stdev},
            "calibration": calibration,
            "meta": {"material": material, "has_work_function": "work_function_lo_ev" in inputs,
                     "measured_sign": (mean > 0) - (mean < 0), "mean_over_stdev": mean / stdev},
        })
    probes = [{"inputs": {"material": name, "counter_material": "Hg (liquid)", "counter_work_function_ev": mercury,
                          "temperature_k": temperature, "relative_humidity_percent": humidity,
                          "work_function_lo_ev": lo, "work_function_hi_ev": hi,
                          "relative_permittivity_lo": eps_lo, "relative_permittivity_hi": eps_hi},
               "n": {"charge_density_uc_m2": 1}} for name, lo, hi, eps_lo, eps_hi in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
