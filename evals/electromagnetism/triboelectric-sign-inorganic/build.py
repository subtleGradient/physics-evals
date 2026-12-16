"""One case per inorganic solid: the sign of the charge it carries after contact with liquid mercury, given its work function.

Source: the source-data spreadsheet of Zou et al. 2020 (Figs. 3 and 4), extracted by data/triboelectric-zou/extract.py.
A material is a case if the spreadsheet gives a work function for it and its measured charge density is
at least three printed standard deviations from zero (rule fixed before any theory was run).

The target is +1 or -1.  The 'sigma' of 0.4 is a scoring convention for a yes-or-no result, not a
measurement error: a wrong sign costs 25 in chi-squared, an answer of zero costs 6.25.
"""
import csv
import re

MERCURY_WORK_FUNCTION_EV = 4.475      # as printed in the paper's text (its reference 11), handed to theories as an input
MIN_SIGNIFICANCE = 3.0
SIGN_SIGMA = 0.4


def build(ctx):
    with open(ctx.data("triboelectric-zou/zou2020_inorganic.csv"), newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    cases, left_out = [], []
    for row in rows:
        value, stdev = float(row["tecd_uc_m2"]), float(row["stdev_uc_m2"])
        if not row["work_function_low_ev"]:
            continue
        if abs(value) < MIN_SIGNIFICANCE * stdev:
            left_out.append(row["material"])
            continue
        cases.append({
            "id": re.sub(r"[^a-z0-9]+", "-", row["material"].lower()).strip("-"),
            "inputs": {"material": row["material"], "counter_material": "mercury",
                       "work_function_low_ev": float(row["work_function_low_ev"]),
                       "work_function_high_ev": float(row["work_function_high_ev"]),
                       "counter_work_function_ev": MERCURY_WORK_FUNCTION_EV},
            "targets": {"charge_sign": 1.0 if value > 0 else -1.0},
            "sigma": {"charge_sign": SIGN_SIGMA},
            "meta": {"charge_density_uc_m2": value, "stdev_uc_m2": stdev,
                     "dielectric_constant_as_printed": row["dielectric_constant_as_printed"]},
        })
    probes = [{"inputs": {"material": "made-up oxide", "counter_material": "mercury", "work_function_low_ev": low,
                          "work_function_high_ev": high, "counter_work_function_ev": MERCURY_WORK_FUNCTION_EV}}
              for low, high in ((3.2, 3.4), (6.1, 6.3))]
    return {"cases": cases, "probe_inputs": probes}
