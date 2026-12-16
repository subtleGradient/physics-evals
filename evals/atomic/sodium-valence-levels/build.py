"""Binding energies of the valence electron of neutral sodium, level by level, with nothing given but the atom (NIST ASD).

Every number is read from the owner's download of the NIST level list; nothing is retyped.  Rules, all fixed
before any theory was run:

  measured      a level 2p6 nl (l = s to g) whose value carries no bracket (ASD marks interpolated, extrapolated
                and Ritz-fitted values with square brackets; data/nist-spectra-sodium/PROVENANCE.md)
  unresolved    where the file prints one value for the two J of a doublet (one row with "J1,J2", or two rows
                with the same printed value), that is one measurement, asked once as J = l + 1/2
  target        (first ionization limit) - (level), eV; for 3s the limit itself
  sigma         quadrature sum of the printed uncertainties of the level and of the limit
"""
import csv
import math
import re

SOURCE = "08_nist-atomic-spectra-zeeman-franck-hertz/levels/Na_I_levels_eV_lande-g.csv"
VALENCE = re.compile(r"^2p6\.(\d+)([spdfg])$")          # one electron outside the closed neon core
LETTERS = "spdfg"
NUCLEAR_CHARGE, CORE_ELECTRONS, MASS_NUMBER = 11.0, 10.0, 23      # 23Na is the only stable isotope
LIMIT_LABEL = "Na II (2p6 1S<0>)"


def clean(cell):
    """NIST's CSV wraps every text cell as ="..." so that spreadsheets keep it as text."""
    return cell.strip().removeprefix("=").strip('"').strip()


def read_levels(path):
    """-> (rows, limit): rows = [{n, l, twice_j (list), level_ev, unc_ev, measured, printed}] in file order."""
    with open(path, encoding="utf-8", newline="") as handle:
        table = list(csv.reader(handle))
    header = table[0]
    col = {name: header.index(name) for name in ("Configuration", "Term", "J", "Prefix", "Level (eV)", "Suffix", "Uncertainty (eV)")}
    rows, limit = [], None
    for line in table[1:]:
        cell = {name: clean(line[index]) for name, index in col.items()}
        entry = {"level_ev": float(cell["Level (eV)"]), "unc_ev": float(cell["Uncertainty (eV)"]), "printed": cell["Level (eV)"],
                 "measured": cell["Prefix"] == "" and cell["Suffix"] == ""}
        if cell["Term"] == "Limit":
            if cell["Configuration"] != LIMIT_LABEL:
                raise ValueError(f"first limit is not the ground level of Na+: {cell['Configuration']}")
            limit = entry
            break
        match = VALENCE.match(cell["Configuration"])
        if match:
            entry.update(n=int(match.group(1)), l=LETTERS.index(match.group(2)),
                         twice_j=[int(text.split("/")[0]) for text in cell["J"].split(",")])
            rows.append(entry)
    return rows, limit


def inputs_for(n, l, twice_j, atomic_mass_u):
    return {"nuclear_charge": NUCLEAR_CHARGE, "core_electrons": CORE_ELECTRONS, "atomic_mass_u": atomic_mass_u,
            "n": float(n), "l": float(l), "j": twice_j / 2.0}


def build(ctx):
    rows, limit = read_levels(ctx.uploads(SOURCE))
    if limit is None or not limit["measured"]:
        raise ValueError("the first ionization limit of Na I is missing or bracketed")
    atomic_mass_u = ctx.pack_module().ame_atomic_mass_u(ctx, int(NUCLEAR_CHARGE), MASS_NUMBER)[0]      # AME2020, neutral 23Na
    by_shell = {}
    for row in rows:
        by_shell.setdefault((row["n"], row["l"]), []).append(row)
    cases, probes, skipped, probed_l = [], [], [], set()
    for (n, l), members in sorted(by_shell.items(), key=lambda item: (item[0][1], item[0][0])):
        printed = {member["printed"] for member in members}
        unresolved = l > 0 and len(printed) == 1            # one row for both J, or two rows with the same value
        for member in members:
            for twice_j in member["twice_j"]:
                name = f"na-{n}{LETTERS[l]}-j{twice_j}half"
                if unresolved and twice_j != 2 * l + 1:
                    skipped.append(f"{name}: doublet unresolved, asked once as J = l + 1/2")
                    continue
                if not member["measured"]:
                    if l not in probed_l and twice_j == 2 * l + 1:       # one off-grid question per l: its first bracketed level
                        probes.append({"inputs": inputs_for(n, l, twice_j, atomic_mass_u), "n": {"binding_energy_ev": 1}})
                        probed_l.add(l)
                    continue
                cases.append({
                    "id": name,
                    "inputs": inputs_for(n, l, twice_j, atomic_mass_u),
                    "targets": {"binding_energy_ev": limit["level_ev"] - member["level_ev"]},
                    "sigma": {"binding_energy_ev": math.sqrt(member["unc_ev"] ** 2 + limit["unc_ev"] ** 2)},
                    "meta": {"level_ev_printed": member["printed"], "limit_ev_printed": limit["printed"],
                             "unc_level_ev": member["unc_ev"], "unc_limit_ev": limit["unc_ev"], "doublet_unresolved": unresolved},
                })
    return {"cases": cases, "probe_inputs": probes, "skipped": skipped}
