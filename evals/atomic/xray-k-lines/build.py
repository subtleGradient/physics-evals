"""K-alpha X-ray lines of the elements, neon to fermium: the measured energies of the NIST table.

Source: the NIST X-ray Transition Energies database (Deslattes, Kessler, Indelicato, de Billy, Lindroth and
Anton, Rev. Mod. Phys. 75, 35 (2003)), one page per element in upload folder 07, read here as uploaded.
Only the column "Experimental energy, Direct" is used: a wave-length measured by crystal diffraction and
converted to energy.  The columns "Combined" (differences of other measurements) and "Theoretical" (the
authors' relativistic many-body calculation) are not used.

Two questions per element:
  k_alpha1_ev            energy of the K-L3 line (a 2p3/2 electron fills a 1s vacancy)
  k_alpha_splitting_ev   K-L3 minus K-L2, the splitting of the K-alpha doublet (both lines measured directly)
Rows that the table marks as a blend of the two lines (neon, sodium) give neither.
"""
import html
import math
import re
from pathlib import Path

DIRECTORY = "07_nist-photon-cross-sections-xcom/xray-transition-energies"
OFF_GRID_Z = (5, 8, 15, 43, 61, 72, 84, 86, 87, 89, 104, 110)       # no direct measurement in the table, or no page


def number(text):
    """'74 970.11(17)' -> (74970.11, 0.17); '85 434(17)' -> (85434.0, 17.0); '' -> None."""
    match = re.fullmatch(r"(\d+)(?:\.(\d+))?\((\d+)\)", text.replace("\xa0", "").replace(" ", ""))
    if not match:
        return None
    whole, fraction, uncertainty = match.group(1), match.group(2) or "", match.group(3)
    return float(whole + ("." + fraction if fraction else "")), int(uncertainty) * 10.0 ** (-len(fraction))


def transitions(path):
    """{(mass number or None, transition): {"direct": (value, unc) or None, "blend": text}} of one element page.
    Pages of the heaviest elements carry a first column with the mass number of the isotope measured."""
    text = Path(path).read_text(errors="replace")
    body = text[text.find("<thead>"):]
    found = {}
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", body, flags=re.S | re.I):
        cells = [html.unescape(re.sub(r"<[^>]+>", "", cell)).strip() for cell in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, flags=re.S | re.I)]
        mass = None
        if len(cells) == 8 and re.fullmatch(r"\d+", cells[0]):
            mass, cells = int(cells[0]), cells[1:]
        if len(cells) == 7 and re.fullmatch(r"[KLMN]\d?(?:[LMNOP]\d| edge)", cells[0]):
            found[(mass, cells[0])] = {"direct": number(cells[2]), "blend": cells[5]}
    return found


def measured(directory):
    """[(Z, symbol, mass number or None, K-L3 (value, unc), K-L2 (value, unc) or None)] for unblended direct K-L3."""
    out = []
    for path in sorted(Path(directory).glob("z*_all-transitions_eV.html")):
        z, symbol = int(path.name[1:4]), path.name.split("_")[1]
        table = transitions(path)
        for mass in sorted({key[0] for key in table}, key=lambda m: m or 0):
            l3, l2 = table.get((mass, "KL3")), table.get((mass, "KL2"))
            if not l3 or not l3["direct"] or l3["blend"]:
                continue
            out.append((z, symbol, mass, l3["direct"], l2["direct"] if l2 and l2["direct"] and not l2["blend"] else None))
    return out


def build(ctx):
    cases = []
    for z, symbol, mass, l3, l2 in measured(ctx.uploads(DIRECTORY)):
        inputs = {"nuclear_charge": z}
        label = symbol
        if mass:
            inputs["mass_number"] = mass
            label = f"{symbol}-{mass}"
        cases.append({"id": f"{label}:K-alpha1", "inputs": dict(inputs), "targets": {"k_alpha1_ev": l3[0]}, "sigma": {"k_alpha1_ev": l3[1]},
                      "meta": {"Z": z}})
        if l2:
            cases.append({"id": f"{label}:splitting", "inputs": dict(inputs),
                          "targets": {"k_alpha_splitting_ev": round(l3[0] - l2[0], 6)},
                          "sigma": {"k_alpha_splitting_ev": round(math.hypot(l3[1], l2[1]), 6)}, "meta": {"Z": z}})
    asked = {case["inputs"]["nuclear_charge"] for case in cases}
    if asked & set(OFF_GRID_Z):
        raise ValueError(f"off-grid elements are among the scored ones: {sorted(asked & set(OFF_GRID_Z))}")
    probes = [{"inputs": {"nuclear_charge": z}, "n": {"k_alpha1_ev": 1}} for z in OFF_GRID_Z]
    return {"cases": cases, "probe_inputs": probes}


if __name__ == "__main__":
    rows = measured(Path.home() / "Uploads" / DIRECTORY)
    print(len(rows), "direct unblended K-L3 measurements;", sum(1 for row in rows if row[4]), "with K-L2")
    for z, symbol, mass, l3, l2 in rows:
        print(f"{z:3d} {symbol:>2} {mass or '':>4} K-L3 {l3[0]:12.4f} +- {l3[1]:<8g}" + (f"  splitting {l3[0] - l2[0]:10.4f} +- {math.hypot(l3[1], l2[1]):.2g}" if l2 else ""))
