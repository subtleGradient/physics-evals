"""Forty-nine cases: the measured term values of the valence electron of neutral sodium (NIST ASD 5.12, Na I).

A case is one level 2p6 nl (j) of the table that carries no bracket (an "essentially experimental" value).
The target is the term value, the energy needed to remove the valence electron from that level and
leave Na+ in its ground level:  limit minus level.  For the ground level it is the limit itself.

Sigma: the table's uncertainties of the level and of the limit, in quadrature (the limit's, 2.5e-7 eV, is
common to all cases; see eval.yaml).  The two j levels of an nf or ng term carry one tabulated value:
they are one case, labelled with the higher j.
"""
import csv
import math
import re

L_LETTERS = "spdfgh"
VALENCE = re.compile(r"2p6\.(\d+)([a-z])")
ATOMIC_NUMBER, MASS_NUMBER, CORE_ELECTRONS = 11, 23, 10


def _cell(text):
    text = text.strip()
    return text[2:-1].strip() if text.startswith('="') else text


def table(ctx):
    rows = []
    with open(ctx.data("nist-asd-spectra/levels/Na_I_levels_eV_lande-g.csv"), newline="") as handle:
        reader = csv.reader(handle)
        header = [name.strip() for name in next(reader)]
        for raw in reader:
            rows.append(dict(zip(header, (_cell(cell) for cell in raw))))
    return rows


def valence_levels(ctx):
    """(limit, uncertainty, levels): levels are dicts n, l, j (list of the j values sharing the entry), level_ev, unc_ev, measured."""
    rows = table(ctx)
    limit = next(row for row in rows if row["Term"] == "Limit")
    merged = {}
    for row in rows:
        match = VALENCE.fullmatch(row["Configuration"])
        if not match:
            continue
        n, l = int(match.group(1)), L_LETTERS.index(match.group(2))
        js = [int(part.split("/")[0]) / 2.0 for part in row["J"].split(",")]
        key = (n, l, row["Level (eV)"]) if row["Level (eV)"] else (n, l, row["J"])
        entry = merged.setdefault(key, {"n": n, "l": l, "j": [], "level_ev": float(row["Level (eV)"]),
                                        "unc_ev": float(row["Uncertainty (eV)"]), "measured": not (row["Prefix"] or row["Suffix"])})
        entry["j"].extend(js)
    levels = sorted(merged.values(), key=lambda level: (level["l"], level["n"], max(level["j"])))
    return float(limit["Level (eV)"]), float(limit["Uncertainty (eV)"]), levels


def nuclear_mass_u(ctx):
    shared = ctx.pack_module()
    atomic, _ = shared.ame_atomic_mass_u(ctx, ATOMIC_NUMBER, MASS_NUMBER)
    electron = shared.codata(ctx)["electron mass in u"][0]
    return atomic - ATOMIC_NUMBER * electron


def inputs_of(level, mass):
    return {"nuclear_charge": float(ATOMIC_NUMBER), "nuclear_mass_u": mass, "core_electrons": float(CORE_ELECTRONS),
            "n": float(level["n"]), "l": float(level["l"]), "j": max(level["j"])}


def build(ctx):
    limit, limit_unc, levels = valence_levels(ctx)
    mass = nuclear_mass_u(ctx)
    cases, low_l, high_l = [], [], []
    for level in levels:
        inputs = inputs_of(level, mass)
        if not level["measured"]:
            # interpolated by the database: asked, not scored (four levels with l <= 3, four with l >= 4)
            bucket = low_l if level["l"] <= 3 else high_l
            if level["n"] <= 14 and len(level["j"]) == 1 and len(bucket) < 4:
                bucket.append({"inputs": inputs})
            continue
        ground = level["level_ev"] == 0.0
        label = f"{level['n']}{L_LETTERS[level['l']]}" + "".join(f"_{int(2 * j)}/2" for j in sorted(level["j"]))
        cases.append({
            "id": label.replace("/", "-"),
            "inputs": inputs,
            "targets": {"term_value_ev": limit - level["level_ev"]},
            "sigma": {"term_value_ev": limit_unc if ground else math.hypot(limit_unc, level["unc_ev"])},
            "meta": {"label": label, "level_ev": level["level_ev"], "level_unc_ev": level["unc_ev"], "j_values": sorted(level["j"])},
        })
    return {"cases": cases, "probe_inputs": low_l + high_l}
