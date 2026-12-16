"""Measured Lande g-factors of the levels of neutral mercury that carry a Russell-Saunders term label (NIST ASD)."""
import csv
import re

SOURCE = "08_nist-atomic-spectra-zeeman-franck-hertz/levels/Hg_I_levels_eV_lande-g.csv"
L_OF = {letter: number for number, letter in enumerate("SPDFGH")}
TERM = re.compile(r"^([1-9])([SPDFGH])\*?$")          # 3P*, 1D, 3S ...: multiplicity, letter, optional parity mark
OFF_GRID = [(3.0, 1.0, 4.0), (1.0, 0.5, 1.5), (2.0, 0.5, 1.5), (0.0, 1.5, 1.5), (3.0, 0.0, 3.0)]   # 3F4, 2P3/2, 2D3/2, 4S3/2, 1F3


def clean(cell):
    """NIST's CSV wraps every text cell as ="..." so that spreadsheets keep it as text."""
    return cell.strip().removeprefix("=").strip('"').strip()


def build(ctx):
    with open(ctx.uploads(SOURCE), encoding="utf-8", newline="") as handle:
        rows = list(csv.reader(handle))
    header = rows[0]
    column = {name: header.index(name) for name in ("Configuration", "Term", "J", "Level (eV)", "Lande")}
    cases, skipped = [], []
    for row in rows[1:]:
        printed = clean(row[column["Lande"]])
        if not printed:
            continue
        configuration, term, j = clean(row[column["Configuration"]]), clean(row[column["Term"]]), clean(row[column["J"]])
        match = TERM.match(term)
        if not match:
            skipped.append(f"{configuration} {term} J={j}")            # J1K-coupled levels of 5d9 6s2 6p: no L and S to give
            continue
        decimals = len(printed.split(".")[1])
        cases.append({
            "id": f"hg-{configuration.split('.')[-1]}-{term.rstrip('*')}{j}".lower(),
            "inputs": {"orbital_l": float(L_OF[match.group(2)]), "spin_s": (int(match.group(1)) - 1) / 2.0, "total_j": float(j),
                       "level": f"Hg I {configuration} {term} J={j}"},
            "targets": {"g_factor": float(printed)},
            "sigma": {"g_factor": 10.0 ** (-decimals)},
            "meta": {"printed": printed, "level_ev": clean(row[column["Level (eV)"]]), "configuration": configuration, "term": term},
        })
    probes = [{"inputs": {"orbital_l": l, "spin_s": s, "total_j": j, "level": "none (off-grid question)"}, "n": {"g_factor": 1}}
              for l, s, j in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes, "skipped": skipped}
