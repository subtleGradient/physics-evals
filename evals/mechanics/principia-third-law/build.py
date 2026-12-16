"""Eight cases: one per observer and system, from Book III of the Principia (Phenomena I, II, IV).

A case gives the periodic times of the bodies of one system and asks for log10 of their distances;
one additive constant per case (the observer's unit of length) is profiled out by the harness.

Error model (fixed before any theory was run, see eval.yaml): the residual scatter of the
observers-by-bodies table of log10(distance) after removing one constant per observer and one per
body.  Jupiter's value is also used for Pound and for Saturn's moons.
"""
import math

import yaml


def _value(v):
    return float(v) if not isinstance(v, list) else v[0] + v[1] / v[2]


def _days(p):
    return p[0] + p[1] / 24.0 + p[2] / 1440.0 + p[3] / 86400.0


def _two_way_sigma(table):
    """Residual rms of a rows-by-columns table after removing row and column means."""
    rows, cols = len(table), len(table[0])
    grand = sum(map(sum, table)) / (rows * cols)
    row_mean = [sum(r) / cols for r in table]
    col_mean = [sum(table[i][j] for i in range(rows)) / rows for j in range(cols)]
    ss = sum((table[i][j] - row_mean[i] - col_mean[j] + grand) ** 2 for i in range(rows) for j in range(cols))
    return math.sqrt(ss / ((rows - 1) * (cols - 1)))


def build(ctx):
    data = yaml.safe_load(ctx.data("principia/phenomena.yaml").read_text(encoding="utf-8"))
    cases = []

    def add(case_id, system, periods, distances, sigma, printed, unit):
        observer = case_id.split("-", 1)[1]
        cases.append({
            "id": case_id,
            "inputs": {"system": system, "observer": observer, "periods_days": [round(p, 6) for p in periods]},
            "targets": {"log10_distance": [math.log10(d) for d in distances]},
            "sigma": {"log10_distance": [sigma] * len(distances)},
            "free_offset": {"log10_distance": True},
            "meta": {"distances_as_printed": printed, "unit": unit, "sigma_fraction_of_distance": sigma * math.log(10.0)},
        })

    jup = data["jupiter"]
    jup_periods = [_days(p) for p in jup["periods"]]
    jup_tables = {name: [_value(v) for v in row["values"]] for name, row in jup["distances"].items()}
    sigma_jup = _two_way_sigma([[math.log10(d) for d in row] for row in jup_tables.values()])
    for name, row in jup_tables.items():
        add(f"jupiter-{name.replace('_', '-')}", "jupiter", jup_periods, row, sigma_jup, jup["distances"][name]["values"], jup["unit"])
    pound = jup["pound"]
    add("jupiter-pound-micrometer", "jupiter", [jup_periods[s - 1] for s in pound["satellites"]],
        [60.0 * m + s for m, s in pound["values"]], sigma_jup, pound["values"], pound["unit"])

    sat = data["saturn"]
    add("saturn-cassini", "saturn", [_days(p) for p in sat["periods"]],
        [_value(v) for v in sat["distances"]["cassini"]["values"]], sigma_jup, sat["distances"]["cassini"]["values"], sat["unit"])

    pl = data["planets"]
    keep = [i for i, name in enumerate(pl["order"]) if name != "earth"]
    tables = {name: [float(row["values"][i]) for i in keep] for name, row in pl["distances"].items()}
    sigma_pl = _two_way_sigma([[math.log10(d) for d in row] for row in tables.values()])
    for name, row in tables.items():
        add(f"planets-{name}", "sun", [pl["periods_days"][i] for i in keep], row, sigma_pl, row, pl["unit"])

    # Off-grid questions, asked and not scored: bodies that were not in the tables.
    probes = [
        {"inputs": {"system": "jupiter", "observer": "nobody", "periods_days": [0.5, 2.5, 30.0]}, "n": {"log10_distance": 3}},
        {"inputs": {"system": "sun", "observer": "nobody", "periods_days": [30.0, 1680.0, 30687.0]}, "n": {"log10_distance": 3}},
    ]
    return {"cases": cases, "probe_inputs": probes}
