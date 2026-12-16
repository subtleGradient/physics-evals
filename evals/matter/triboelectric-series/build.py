"""One case per material: the charge per area left on a plate of an inorganic solid after it has
touched liquid mercury, measured by Zou et al. (2020) on at least three samples each.

Targets and their standard deviations are read from the paper's source-data spreadsheet
(data/zou-triboelectric/zou2020_inorganic.csv, written by extract.py).  The work functions and
dielectric constants given to the theory are the literature ranges the authors tabulated
(zou2020_table_s2.yaml, typed from the supplementary PDF and machine-checked).

A rule of thumb has a scale that nothing fixes.  Under the repository's rules it fits that scale on
the dev split (./pe dev-data matter/triboelectric-series) and declares it; thirty per cent of the
materials are held out by hash.
"""
import csv

import yaml

CELSIUS_ZERO_K = 273.15

# Questions without a measurement behind them: (name, work function lo and hi in eV, permittivity lo and hi)
OFF_GRID = [("a solid that was not measured", 4.0, 4.2, 10.0, 10.0),
            ("another", 5.6, 5.9, 40.0, 60.0)]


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
    cases = []
    for material, inputs, mean, stdev in rows:
        cases.append({
            "id": case_id_of(material),
            "inputs": inputs,
            "targets": {"charge_density_uc_m2": mean},
            "sigma": {"charge_density_uc_m2": stdev},
            "meta": {"material": material, "has_work_function": "work_function_lo_ev" in inputs,
                     "measured_sign": (mean > 0) - (mean < 0), "mean_over_stdev": mean / stdev},
        })
    probes = [{"inputs": {"material": name, "counter_material": "Hg (liquid)", "counter_work_function_ev": mercury,
                          "temperature_k": temperature, "relative_humidity_percent": humidity,
                          "work_function_lo_ev": lo, "work_function_hi_ev": hi,
                          "relative_permittivity_lo": eps_lo, "relative_permittivity_hi": eps_hi},
               "n": {"charge_density_uc_m2": 1}} for name, lo, hi, eps_lo, eps_hi in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
