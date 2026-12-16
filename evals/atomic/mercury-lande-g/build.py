"""Twenty cases: the measured Lande g-factors of levels of neutral mercury (NIST ASD 5.12, Hg I).

A case is one level.  Its inputs are the spectroscopic designation of the level as ASD prints it and, for
the levels of a configuration 6s nl, the measured energies of the four levels of that configuration
(three of the triplet, one singlet), which is what a calculation of the mixing of singlet and triplet
needs.  The target is the number in the column 'Lande'.

Sigma: ASD prints no uncertainty for g.  One unit of the last printed digit is used (see eval.yaml,
theory_laden; fixed before any theory was run).
"""
import csv
import re

L_LETTERS = "spdfgh"
TERM_LETTERS = "SPDFGH"
TWO_ELECTRON = re.compile(r"5d10\.6s\.(\d+)([a-z])")
CORE_EXCITED = re.compile(r"5d9\.6s2\.\(2D<(\d)/2>\)\.(\d+)([a-z])")
JK_TERM = re.compile(r"2\[(\d+)/2\]\*?")


def _cell(text):
    text = text.strip()
    return text[2:-1].strip() if text.startswith('="') else text


def levels(ctx):
    rows = []
    with open(ctx.data("nist-asd-spectra/levels/Hg_I_levels_eV_lande-g.csv"), newline="") as handle:
        reader = csv.reader(handle)
        header = [name.strip() for name in next(reader)]
        for raw in reader:
            rows.append(dict(zip(header, (_cell(cell) for cell in raw))))
    return rows


def _measured_energy(row):
    """Energy in eV if the row is flagged as essentially experimental, else None."""
    if row["Prefix"] or row["Suffix"] or not row["Level (eV)"]:
        return None
    return float(row["Level (eV)"])


def _siblings(rows, n, letter):
    """Energies of the levels of 5d10 6s nl: ([triplet J = l-1, l, l+1], singlet); None where one is missing."""
    l = L_LETTERS.index(letter)
    found = {}
    for row in rows:
        if row["Configuration"] == f"5d10.6s.{n}{letter}" and row["Term"].rstrip("*") in ("1" + TERM_LETTERS[l], "3" + TERM_LETTERS[l]):
            found[(row["Term"][0], row["J"])] = _measured_energy(row)
    triplet = [found.get(("3", str(j))) for j in range(max(l - 1, 0), l + 2) if not (l == 0 and j != 1)]
    singlet = found.get(("1", str(l)))
    if singlet is None or any(energy is None for energy in triplet):
        return None
    return triplet, singlet


def _inputs(rows, row):
    """Inputs of one level, or None if its designation is not one of the two kinds handled."""
    match = TWO_ELECTRON.fullmatch(row["Configuration"])
    if match and "/" not in row["J"] and "," not in row["J"]:
        n, letter = int(match.group(1)), match.group(2)
        siblings = _siblings(rows, n, letter)
        if siblings is None:
            return None
        return {"nuclear_charge": 80.0, "coupling": "LS", "n": float(n), "l": float(L_LETTERS.index(letter)),
                "multiplicity": float(row["Term"][0]), "j": float(row["J"]),
                "triplet_energies_ev": siblings[0], "singlet_energy_ev": siblings[1]}
    match, term = CORE_EXCITED.fullmatch(row["Configuration"]), JK_TERM.fullmatch(row["Term"])
    if match and term:
        return {"nuclear_charge": 80.0, "coupling": "J1K", "core_l": 2.0, "core_multiplicity": 2.0,
                "core_j": int(match.group(1)) / 2.0, "n": float(match.group(2)), "l": float(L_LETTERS.index(match.group(3))),
                "k": int(term.group(1)) / 2.0, "j": float(row["J"])}
    return None


def _last_digit(text):
    return 10.0 ** -len(text.split(".")[1]) if "." in text else 1.0


def build(ctx):
    rows = levels(ctx)
    cases, probes = [], []
    for row in rows:
        inputs = _inputs(rows, row)
        if inputs is None:
            if row.get("Lande"):
                raise ValueError(f"a level with a measured g has no inputs: {row}")
            continue
        label = f"{row['Configuration']} {row['Term']} J={row['J']}"
        if not row.get("Lande"):
            if inputs["coupling"] == "LS" and inputs["j"] > 0 and len(probes) < 8:
                probes.append({"inputs": inputs})      # asked, not scored: no measured g in the table
            continue
        cases.append({
            "id": re.sub(r"[^0-9A-Za-z]+", "-", label).strip("-"),
            "inputs": inputs,
            "targets": {"g_factor": float(row["Lande"])},
            "sigma": {"g_factor": _last_digit(row["Lande"])},
            "meta": {"label": label, "g_text": row["Lande"], "level_ev": float(row["Level (eV)"])},
        })
    return {"cases": cases, "probe_inputs": probes}
