"""The strongest gamma rays of 32 radioactive nuclides (IAEA LiveChart decay radiations, from ENSDF).

For each nuclide of the folder the gamma rays that follow the decay of its GROUND state are ranked by
intensity (photons per 100 decays, as listed; all decay branches pooled), and the energies of the first and
second are the targets, with the evaluators' uncertainties.  Rows without an energy uncertainty (X-rays and
the nominal 511 keV annihilation entry, which the file lists among the gamma rays) and rows that belong to
an isomer of the parent are left out.  Intensities are used for the ranking only and are not scored: the
files mix normalisations per decay branch.
"""
import csv

DIRECTORY = "06_iaea-gamma-decay-data/decay_radiation_gamma"
NUCLIDES = ("109cd", "113sn", "133ba", "134cs", "137cs", "139ce", "152eu", "154eu", "155eu", "166ho", "192ir", "207bi",
            "208tl", "212pb", "214bi", "214pb", "226ra", "228ac", "22na", "232th", "235u", "238u", "241am", "243am",
            "24na", "252cf", "40k", "54mn", "57co", "60co", "65zn", "88y")
RANKS = (1, 2)
OFF_GRID = ((27, 31), (11, 14), (53, 78), (19, 23), (38, 52), (88, 136), (43, 56), (95, 147))     # parents with no file here


def strongest(path):
    """[(energy_keV, unc_keV, intensity)] of the ground-state decay, most intense first; plus (Z, N, symbol)."""
    with open(path, newline="") as handle:
        rows = list(csv.DictReader(handle))
    lines = []
    for row in rows:
        if float(row["p_energy"] or 0.0) != 0.0 or not row["unc_en"].strip() or not row["intensity"].strip():
            continue
        lines.append((float(row["energy"]), float(row["unc_en"]), float(row["intensity"])))
    lines.sort(key=lambda line: -line[2])
    return lines, (int(rows[0]["p_z"]), int(rows[0]["p_n"]), rows[0]["p_symbol"])


def build(ctx):
    shared = ctx.pack_module()
    cases = []
    for nuclide in NUCLIDES:
        lines, (z, n, symbol) = strongest(ctx.uploads(f"{DIRECTORY}/{nuclide}_gamma.csv"))
        for rank in RANKS:
            if rank > len(lines):
                continue
            energy, unc, intensity = lines[rank - 1]
            cases.append({
                "id": f"{shared.name(z, n, symbol)}:line{rank}",
                "inputs": {"Z": z, "N": n, "rank": rank},
                "targets": {"gamma_energy_kev": energy},
                "sigma": {"gamma_energy_kev": unc},
                "meta": {"A": z + n, "listed_intensity_per_100_decays": intensity},
            })
    asked = {(case["inputs"]["Z"], case["inputs"]["N"]) for case in cases}
    if asked & set(OFF_GRID):
        raise ValueError("an off-grid parent is among the scored ones")
    probes = [{"inputs": {"Z": z, "N": n, "rank": 1}} for z, n in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
