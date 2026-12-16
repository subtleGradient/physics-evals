"""Binding energies of the valence electron of neutral sodium along its s, p, d and f series (NIST ASD).

Every number is read from the owner's download of the NIST level list; nothing is retyped.  Rules, all fixed
before any theory was run:

  measured      a level whose value carries no bracket (ASD marks interpolated, extrapolated and Ritz-fitted
                values with square brackets; data/nist-spectra-sodium/PROVENANCE.md)
  series        the levels 2p6 nl with one l and one J, in order of n
  unresolved    where the file prints one and the same value for the two J of a doublet, that is one measurement:
                it is asked once, in the series J = l + 1/2, and serves as a known member in both series
  known members the two nearest lower measured members of the same series (not always n - 1 and n - 2:
                9p is bracketed)
  target        (first ionization limit) - (level), eV
  sigma         quadrature sum of the printed uncertainties of the level, of the limit and of the two known levels
"""
import csv
import math
import re

SOURCE = "08_nist-atomic-spectra-zeeman-franck-hertz/levels/Na_I_levels_eV_lande-g.csv"
VALENCE = re.compile(r"^2p6\.(\d+)([spdf])$")          # one electron outside the closed neon core
L_OF = {"s": 0, "p": 1, "d": 2, "f": 3}
NUCLEAR_CHARGE, CORE_ELECTRONS, MASS_NUMBER = 11.0, 10.0, 23      # 23Na is the only stable isotope
LIMIT_LABEL = "Na II (2p6 1S<0>)"


def clean(cell):
    """NIST's CSV wraps every text cell as ="..." so that spreadsheets keep it as text."""
    return cell.strip().removeprefix("=").strip('"').strip()


def read_levels(path):
    """-> (levels, limit): levels[(l, 2J)] = [{n, level_ev, unc_ev, measured, printed}, ...] sorted by n."""
    with open(path, encoding="utf-8", newline="") as handle:
        rows = list(csv.reader(handle))
    header = rows[0]
    col = {name: header.index(name) for name in ("Configuration", "Term", "J", "Prefix", "Level (eV)", "Suffix", "Uncertainty (eV)")}
    levels, limit = {}, None
    for row in rows[1:]:
        cell = {name: clean(row[index]) for name, index in col.items()}
        if cell["Term"] == "Limit":
            if cell["Configuration"] != LIMIT_LABEL:
                raise ValueError(f"first limit is not the ground level of Na+: {cell['Configuration']}")
            limit = {"level_ev": float(cell["Level (eV)"]), "unc_ev": float(cell["Uncertainty (eV)"]), "printed": cell["Level (eV)"],
                     "measured": cell["Prefix"] == "" and cell["Suffix"] == ""}
            break
        match = VALENCE.match(cell["Configuration"])
        if not match:
            continue
        n, l = int(match.group(1)), L_OF[match.group(2)]
        for j_text in cell["J"].split(","):              # "5/2,7/2": one unresolved row stands for both J
            twice_j = int(j_text.split("/")[0])
            levels.setdefault((l, twice_j), []).append({
                "n": n, "level_ev": float(cell["Level (eV)"]), "unc_ev": float(cell["Uncertainty (eV)"]), "printed": cell["Level (eV)"],
                "measured": cell["Prefix"] == "" and cell["Suffix"] == ""})
    for members in levels.values():
        members.sort(key=lambda m: m["n"])
    return levels, limit


def inputs_for(n, l, twice_j, near, far, limit, atomic_mass_u):
    return {"nuclear_charge": NUCLEAR_CHARGE, "core_electrons": CORE_ELECTRONS, "atomic_mass_u": atomic_mass_u,
            "n": float(n), "l": float(l), "j": twice_j / 2.0,
            "known_n_near": float(near["n"]), "known_binding_ev_near": limit["level_ev"] - near["level_ev"],
            "known_n_far": float(far["n"]), "known_binding_ev_far": limit["level_ev"] - far["level_ev"]}


def build(ctx):
    levels, limit = read_levels(ctx.uploads(SOURCE))
    atomic_mass_u = ctx.pack_module().ame_atomic_mass_u(ctx, int(NUCLEAR_CHARGE), MASS_NUMBER)[0]      # AME2020, neutral 23Na (value; its error, 2e-9 u, plays no part)
    if limit is None or not limit["measured"]:
        raise ValueError("the first ionization limit of Na I is missing or bracketed")
    cases, probes, skipped = [], [], []
    for (l, twice_j), members in sorted(levels.items()):
        letter = "spdf"[l]
        partner = {m["n"]: m for m in levels.get((l, 2 * l + 1), [])} if twice_j == 2 * l - 1 else {}
        first_unmeasured_asked = False
        for member in members:
            lower = [m for m in members if m["n"] < member["n"] and m["measured"]]
            if len(lower) < 2:
                continue
            near, far = lower[-1], lower[-2]
            name = f"na-{member['n']}{letter}-j{twice_j}half"
            if not member["measured"]:
                if not first_unmeasured_asked and twice_j == 2 * l + 1:       # one off-grid question per series: the first bracketed member
                    probes.append({"inputs": inputs_for(member["n"], l, twice_j, near, far, limit, atomic_mass_u), "n": {"binding_energy_ev": 1}})
                    first_unmeasured_asked = True
                continue
            same = partner.get(member["n"])
            if same is not None and same["printed"] == member["printed"]:
                skipped.append(f"{name}: doublet unresolved, asked once as J = l + 1/2")
                continue
            sigma = math.sqrt(member["unc_ev"] ** 2 + limit["unc_ev"] ** 2 + near["unc_ev"] ** 2 + far["unc_ev"] ** 2)
            cases.append({
                "id": name,
                "inputs": inputs_for(member["n"], l, twice_j, near, far, limit, atomic_mass_u),
                "targets": {"binding_energy_ev": limit["level_ev"] - member["level_ev"]},
                "sigma": {"binding_energy_ev": sigma},
                "meta": {"level_ev_printed": member["printed"], "limit_ev_printed": limit["printed"],
                         "unc_level_ev": member["unc_ev"], "unc_limit_ev": limit["unc_ev"],
                         "unc_known_near_ev": near["unc_ev"], "unc_known_far_ev": far["unc_ev"]},
            })
    return {"cases": cases, "probe_inputs": probes, "skipped": skipped}
