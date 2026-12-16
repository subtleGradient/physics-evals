"""Masses of eleven hadrons that a quark-antiquark pair or three quarks cannot hold.

One case per state.  A theory is told the minimal quark content, the charge, the quantum numbers the PDG has
determined ('?' where it has not), which of the listed states with that content it is asked for (counted from
the lightest), and the masses and quantum numbers of twenty-five ordinary hadrons it might be built from.
"""
import csv

import yaml

STATES = "pdg-exotics/exotic_states.csv"
HADRONS = "pdg-exotics/ordinary_hadrons.csv"
VALENCE = "pdg-exotics/valence.yaml"
# Contents in which no state is listed: asked, not scored.
OFF_GRID = [("b bbar u dbar", 1, "1", "1", "+"), ("c c ubar sbar", 1, "1/2", "1", "+")]


def build(ctx):
    with open(ctx.data(HADRONS), newline="") as handle:
        hadrons = list(csv.DictReader(handle))
    with open(ctx.data(STATES), newline="") as handle:
        states = list(csv.DictReader(handle))
    valence = yaml.safe_load(ctx.data(VALENCE).read_text(encoding="utf-8"))["states"]
    table = {
        "hadron_names": [row["name"] for row in hadrons],
        "hadron_quarks": [row["quarks"] for row in hadrons],
        "hadron_charge": [int(row["charge"]) for row in hadrons],
        "hadron_isospin": [row["isospin"] for row in hadrons],
        "hadron_spin": [row["spin"] for row in hadrons],
        "hadron_parity": [row["parity"] for row in hadrons],
        "hadron_masses_mev": [float(row["mass_mev"]) for row in hadrons],
    }
    groups = {}
    for row in states:
        key = (valence[row["pdgid"]]["valence"], valence[row["pdgid"]]["charge"], row["isospin"])
        groups.setdefault(key, []).append(row)
    cases = []
    for (content, charge, isospin), members in groups.items():
        members.sort(key=lambda row: float(row["mass_mev"]))
        for ordinal, row in enumerate(members, start=1):
            inputs = {"valence": content, "charge": charge, "isospin": isospin, "spin": row["spin"], "parity": row["parity"],
                      "ordinal": ordinal, "states_listed": len(members)}
            inputs.update(table)
            cases.append({
                "id": row["pdgid"],
                "inputs": inputs,
                "targets": {"mass_mev": float(row["mass_mev"])},
                "sigma": {"mass_mev": 0.5 * (float(row["error_plus_mev"]) + float(row["error_minus_mev"]))},
                "meta": {"name": row["name"], "display": row["display"], "value_type": row["value_type"]},
            })
    cases.sort(key=lambda case: case["targets"]["mass_mev"])
    probes = []
    for content, charge, isospin, spin, parity in OFF_GRID:
        inputs = {"valence": content, "charge": charge, "isospin": isospin, "spin": spin, "parity": parity, "ordinal": 1, "states_listed": 0}
        inputs.update(table)
        probes.append({"inputs": inputs, "n": {"mass_mev": 1}})
    return {"cases": cases, "probe_inputs": probes}
