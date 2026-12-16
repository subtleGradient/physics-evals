"""Two cases: the mean density of the Earth from Cavendish's torsion balance, with his first and his second wire.

Targets are the means of the densities in the table of results (p.520), six determinations with the
first wire and twenty-three with the second, as printed.  The error of each mean is the standard
deviation of its determinations over the square root of their number (stated in eval.yaml before
any theory was run).  Cavendish's own mean, 5.48 for both wires, is in the meta; the six values of
the first wire as printed average 5.31.

The inputs are what Cavendish used of the Earth: the length of the seconds pendulum (which is the
local acceleration of gravity) and the Earth's diameter, converted to metres with the exact
definitions of the inch and the foot in astropy.units; and the density of water, from the NIST
table vendored for the matter pack, at 290 K and 0.1 MPa.
"""
import csv
import math
import statistics

import astropy.units as u

WATER_ROW_K = "290.00"


def number(text):
    return float(text.replace(",", "."))


def seconds(text):
    minutes, _, rest = text.partition(",")
    return 60.0 * int(minutes) + int(rest)


def water_density(ctx):
    with open(ctx.data("nist-webbook-water/isobar_0.1MPa_274-600K.tsv"), newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if row["Temperature (K)"].strip() == WATER_ROW_K:
                return float(row["Density (kg/m3)"])
    raise KeyError(WATER_ROW_K)


def build(ctx):
    data = ctx.pack_module().load(ctx, "cavendish_1798")
    apparatus = data["apparatus"]
    inputs = {
        "seconds_pendulum_length_m": apparatus["seconds_pendulum_length_in"]["value"] * u.imperial.inch.to(u.m),
        "earth_diameter_m": apparatus["earth_diameter_ft"]["value"] * u.imperial.ft.to(u.m),
        "water_density_kg_m3": water_density(ctx),
    }
    constant = apparatus["reduction_constant"]["value"]
    cases = []
    for wire, experiments in data["table"]["wires"].items():
        rows = [row for row in data["table"]["rows"] if row["experiment"] in experiments]
        densities = [number(row["density"]) for row in rows]
        uncorrected = []
        for row in rows:
            if row["time_of_vibration"]:
                arm = number(row["motion_corrected"] or row["motion_of_arm"])
                half = arm if "m." in row["motion_of_weights"] else arm / 2.0
                uncorrected.append(round(seconds(row["time_of_vibration"]) ** 2 / (constant * half), 3))
            else:
                uncorrected.append(None)
        mean = statistics.fmean(densities)
        cases.append({
            "id": f"{wire}-wire",
            "inputs": dict(inputs, wire=wire),
            "targets": {"earth_density_over_water": mean},
            "sigma": {"earth_density_over_water": statistics.stdev(densities) / math.sqrt(len(densities))},
            "meta": {"determinations": len(densities), "densities_as_printed": densities,
                     "standard_deviation": statistics.stdev(densities), "cavendish_mean_as_printed": data["published_mean"]["value"],
                     "uncorrected_from_printed_time_and_motion": uncorrected},
        })
    return {"cases": cases}
