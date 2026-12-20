#!/usr/bin/env python3
"""Rebuild tables/nuclear.csv from the author's repository, and check every number against it.

    python3 theories/asymmetric-tensor-tables/derivations/build_tables.py [path to the asymmetric-tensor checkout]

The list of (nuclide, quantity, value) is the transcription made for the audit of
2026-12-15 (empirical/nuclear/model_predictions.json in that repository: "numbers
transcribed from the committed outputs ... cross-checked against the TeX tables").
This script does not trust it: for every value it requires

  * the value, as printed, to occur in the committed output file it is attributed to
    (hard line wraps undone), and
  * a line of 'Nuclear Geometry/Nuclear Geometry.tex' that names the nuclide and
    contains the value; that line number goes into the table as the citation.

A value that fails either test is dropped and reported.  Two energies are
dropped on purpose: the deuteron's (the calibration input of the model, not a
result) and that of 56Fe (two inequivalent statements in the manuscript).
Since 2026-12-20 a third is dropped because the author withdrew it: 40Ca (WITHDRAWN below).
"""
import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / "Uploads/02_asymmetric-tensor-repo/asymmetric-tensor"
NG = REPO / "Nuclear Geometry"
AMBIGUOUS_ENERGY = {
    "56Fe": "two inequivalent statements: -449.03 MeV is the fixed-width tournament value that the text itself says carries a "
            "clamping penalty (tex line 1559); the final statement is a mass per nucleon from a two-step ladder (tex line 1588), "
            "which this table does not convert",
}
WITHDRAWN_ENERGY = {
    "40Ca": "withdrawn by the author on 2026-12-16: '-342.10 MeV ... sits on the sc_grid lower edge' and falls to about -359 MeV "
            "at the variational minimum (https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7763405670; "
            "theories/asymmetric-tensor/upstream/tom-fixes.tex L484)",
}
EXCITATIONS = (
    # Z, N, J, parity, order, value as printed (keV), committed output, text that must be on the cited TeX line
    (4, 4, 2, +1, 1, "3321.1", "trefoil_04_Output.txt", "^8\\text{Be}^*(2_1^+)"),       # a second value, 3232.2 keV "with alpha polarisation", is on the same line
    (6, 6, 2, +1, 1, "4154.5", "trefoil_04_Output.txt", "^{12}\\text{C}^*(2_1^+)"),    # printed as the lab gamma energy, 0.8 keV of recoil below the level energy
    (6, 6, 0, +1, 2, "8370.9", "trefoil_04_Output.txt", "Hoyle"),
)
SYMBOLS = "n H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni".split()


def parse(nuclide):
    a, symbol = re.fullmatch(r"(\d+)([A-Za-z]+)", nuclide).groups()
    z = SYMBOLS.index(symbol)
    return z, int(a) - z, int(a), symbol


def tex_line(lines, a, symbol, token):
    labels = (f"^{{{a}}}\\text{{{symbol}}}", f"^{a}\\text{{{symbol}}}")
    found = [number for number, line in enumerate(lines, start=1) if token in line and any(label in line for label in labels)]
    body = [number for number in found if number > 140]      # prefer the body of the text to the abstract (line 95)
    return (body or found or [None])[0]


def main():
    model = json.loads((REPO / "empirical/nuclear/model_predictions.json").read_text())
    tex = (NG / "Nuclear Geometry.tex").read_text().splitlines()
    outputs = {}

    def output_has(name, token):
        if name not in outputs:
            outputs[name] = re.sub(r"\n(?=\S)", "", (NG / name).read_text())
        return token in outputs[name]

    rows, dropped = [], []
    for entry in model["E0"]:
        z, n, a, symbol = parse(entry["nuc"])
        token = entry.get("token") or f"{entry['E']:.3f}"
        if entry.get("set") == "calib":
            dropped.append((entry["nuc"], "energy", token, "calibration input, not a result"))
            continue
        if entry["nuc"] in AMBIGUOUS_ENERGY or entry["nuc"] in WITHDRAWN_ENERGY:
            reason = AMBIGUOUS_ENERGY.get(entry["nuc"]) or WITHDRAWN_ENERGY[entry["nuc"]]
            dropped.append((entry["nuc"], "energy", token, reason))
            continue
        line = tex_line(tex, a, symbol, token.lstrip("-"))
        if not output_has(entry["src"], token) or line is None:
            dropped.append((entry["nuc"], "energy", token, f"output {output_has(entry['src'], token)}, tex line {line}"))
            continue
        rows.append(("binding_energy_mev", z, n, token.lstrip("-"), entry["src"], line))
    for entry in model["rE"]:
        z, n, a, symbol = parse(entry["nuc"])
        token = f"{entry['r']:.3f}"
        line = tex_line(tex, a, symbol, token)
        if not output_has(entry["src"], token) or line is None:
            dropped.append((entry["nuc"], "radius", token, f"output {output_has(entry['src'], token)}, tex line {line}"))
            continue
        rows.append(("charge_radius_fm", z, n, token, entry["src"], line))
    for entry in model["sep"]:
        z, n, a, symbol = parse(entry["parent"])
        token = entry["token"]                    # as printed: a single-particle energy (particle states) or a hole energy
        value = f"{entry['mod']:.3f}"             # as a separation energy of the parent nuclide
        line = tex_line(tex, a, symbol, token.lstrip("+-"))
        if not output_has(entry["src"], token) or line is None:
            dropped.append((entry["label"], entry["kind"], token, f"output {output_has(entry['src'], token)}, tex line {line}"))
            continue
        rows.append(({"sn": "s_n_mev", "sp": "s_p_mev"}[entry["kind"]], z, n, value, entry["src"], line))
    # the A = 3 mirror splitting is printed as such (in keV) and is not the difference of the two printed energies
    token = "769.2"
    line = next((number for number, text in enumerate(tex, start=1) if "769.2" in text and "Mirror" in text), None)
    if output_has("trefoil_03_Output.txt", "dE_gam = +769.2 keV") and line:
        rows.append(("mirror_difference_kev", 1, 2, token, "trefoil_03_Output.txt", line))
    else:
        dropped.append(("3H-3He", "mirror", token, f"tex line {line}"))

    # level energies printed in the gamma-ray ledger (tex lines 1398, 1404, 1406), in keV as printed
    excitations, cited = [], []
    for z, n, spin, parity, order, token, source, must_contain in EXCITATIONS:
        line = next((number for number, text in enumerate(tex, start=1) if token in text and must_contain in text), None)
        if output_has(source, token) and line:
            excitations.append((z, n, spin, parity, order, token))
            cited.append(("excitation_energy_kev", z, n, f"J={spin} parity={parity:+d} order={order}: {token}", source, line))
        else:
            dropped.append((f"Z={z} N={n} J={spin}", "excitation", token, f"tex line {line}"))
    with open(HERE.parent / "tables" / "excitations.csv", "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["Z", "N", "J", "parity", "order", "energy_kev"])
        writer.writerows(excitations)
    rows += cited

    target = HERE.parent / "tables" / "nuclear.csv"
    target.parent.mkdir(exist_ok=True)
    with open(target, "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["quantity", "Z", "N", "value"])
        writer.writerows(row[:4] for row in rows if row[0] != "excitation_energy_kev")
    # citations are kept apart from the table the theory reads, so that line numbers are not counted as knobs
    with open(HERE / "nuclear_sources.csv", "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["quantity", "Z", "N", "value", "committed_output_file", "line_of_Nuclear_Geometry.tex"])
        writer.writerows(rows)
    print(f"wrote {len(rows) - len(cited)} rows to {target}, {len(excitations)} to tables/excitations.csv, and {len(rows)} citations to {HERE / 'nuclear_sources.csv'}")
    for item in dropped:
        print("dropped:", item)


if __name__ == "__main__":
    main()
