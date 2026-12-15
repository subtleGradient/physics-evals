"""One case per (nuclide, J-pi, order) for the N = Z even-even nuclei with ENSDF level files.

A level is used only if its assignment is definite and no lower level could be
the same J-pi; see the selection rule below and theory_laden in eval.yaml.
"""
import csv
import re

NUCLIDES = ("8be", "12c", "16o", "20ne", "24mg", "28si", "32s", "36ar", "40ca", "44ti", "48cr", "52fe", "56ni", "60zn", "64ge")
STATES = ((2, +1, 1), (4, +1, 1), (3, -1, 1), (0, +1, 2))       # (J, parity, order)
OFF_GRID = ((6, 8), (8, 10), (10, 12), (12, 14), (14, 16), (20, 22), (20, 28), (28, 30), (34, 34), (36, 36), (50, 70), (82, 124))


def definite(assignment):
    return re.fullmatch(r"\d+(/2)?[+-]", assignment) is not None


def could_be(assignment, spin):
    """True if an ENSDF J-pi string leaves room for the given integer spin: blank, or a tentative or
    multiple assignment in which that spin appears."""
    assignment = assignment.strip()
    if not assignment:
        return True
    if definite(assignment):
        return False
    return re.search(rf"(?<![\d/]){spin}(?![\d/])", assignment) is not None


def build(ctx):
    shared = ctx.pack_module()
    cases = []
    for nuclide in NUCLIDES:
        with open(ctx.data(f"iaea-livechart/levels/{nuclide}_levels.csv"), newline="") as handle:
            levels = list(csv.DictReader(handle))
        z, n, symbol = int(levels[0]["z"]), int(levels[0]["n"]), levels[0]["symbol"]
        for spin, parity, order in STATES:
            label = f"{spin}{'+' if parity > 0 else '-'}"
            for index, level in enumerate(levels):
                if level["jp"].strip() != label or level["jp_order"].strip() != str(order):
                    continue
                if not level["energy"] or not level["unc_e"]:
                    break
                if any(could_be(lower["jp"], spin) for lower in levels[:index]):
                    break
                cases.append({
                    "id": f"{shared.name(z, n, symbol)}:{label}_{order}",
                    "inputs": {"Z": z, "N": n, "J": spin, "parity": parity, "order": order},
                    "targets": {"excitation_energy_mev": round(float(level["energy"]) * 1e-3, 9)},
                    "sigma": {"excitation_energy_mev": round(float(level["unc_e"]) * 1e-3, 9)},
                    "split": shared.split_of((z, n)),
                    "meta": {"A": z + n, "half_life": f"{level['half_life']} {level['unit_hl']}".strip()},
                })
                break
    probes = [{"inputs": {"Z": z, "N": n, "J": 2, "parity": 1, "order": 1}} for z, n in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
