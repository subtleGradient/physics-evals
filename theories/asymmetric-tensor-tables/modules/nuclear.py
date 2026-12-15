"""The committed result tables of "Nuclear Geometry", served as what they are: a lookup.

tables/nuclear.csv holds the binding energies, charge radii and separation
energies that the author's numerical modules printed at the pinned commit, as
they appear in the manuscript (citations: derivations/nuclear_sources.csv).
Nothing is computed here except differences of two table entries.
"""
import csv
from pathlib import Path

from pe_theory import Abstain, observable

TABLE = {}
with open(Path(__file__).resolve().parent.parent / "tables" / "nuclear.csv", newline="") as handle:
    for row in csv.DictReader(handle):
        TABLE[(row["quantity"], int(row["Z"]), int(row["N"]))] = float(row["value"])


def entry(quantity, z, n):
    value = TABLE.get((quantity, z, n))
    if value is None:
        raise Abstain("not in the committed tables of Nuclear Geometry")
    return value


EXCITATIONS = {}
with open(Path(__file__).resolve().parent.parent / "tables" / "excitations.csv", newline="") as handle:
    for row in csv.DictReader(handle):
        EXCITATIONS[tuple(int(row[name]) for name in ("Z", "N", "J", "parity", "order"))] = float(row["energy_kev"])


@observable("nucleus.excitation_energy")
def excitation_energy(inputs, ctx):
    key = tuple(inputs[name] for name in ("Z", "N", "J", "parity", "order"))
    if key not in EXCITATIONS:
        raise Abstain("not in the committed tables of Nuclear Geometry")
    return {"excitation_energy_mev": EXCITATIONS[key] / 1000}


@observable("nucleus.binding_energy")
def binding_energy(inputs, ctx):
    return {"binding_energy_mev": entry("binding_energy_mev", inputs["Z"], inputs["N"])}


@observable("nucleus.charge_radius")
def charge_radius(inputs, ctx):
    return {"charge_radius_fm": entry("charge_radius_fm", inputs["Z"], inputs["N"])}


@observable("nucleus.mirror_binding_difference")
def mirror_difference(inputs, ctx):
    """The printed mirror splitting where there is one (A = 3, in keV), else the difference of two printed energies."""
    z, n = inputs["Z"], inputs["N"]
    printed = TABLE.get(("mirror_difference_kev", z, n))
    if printed is not None:
        return {"mirror_difference_mev": printed / 1000}
    return {"mirror_difference_mev": entry("binding_energy_mev", z, n) - entry("binding_energy_mev", n, z)}


@observable("nucleus.separation_energies")
def separation_energies(inputs, ctx):
    """The printed separation energy where there is one, else the difference of two printed energies."""
    z, n = inputs["Z"], inputs["N"]
    outputs = {}
    for name, neighbour in (("s_n_mev", (z, n - 1)), ("s_p_mev", (z - 1, n))):
        if name not in ctx.outputs:
            continue
        printed = TABLE.get((name, z, n))
        outputs[name] = printed if printed is not None else entry("binding_energy_mev", z, n) - entry("binding_energy_mev", *neighbour)
    return outputs
