"""Incoherent (Compton) scattering cross-section per electron, from the NIST XCOM tables.

The XCOM pages give, per element, the mass attenuation coefficient of each process in cm^2/g on a standard
energy grid.  The incoherent column is turned into barn per electron with Z/A of the same element from
Table 1 of the NIST X-ray mass attenuation tables (Hubbell and Seltzer):

    sigma per electron = (mu/rho)_incoh / (N_A * Z/A).

The targets are a calculation, not a measurement: see README.md and counts_note in eval.yaml.
Run  python3 build.py  for the ratio of the table to the free-electron formula, element by element.
"""
import html
import re
from pathlib import Path

XCOM_DIR = "07_nist-photon-cross-sections-xcom/xcom"
Z_OVER_A_TABLE = "07_nist-photon-cross-sections-xcom/xray-mass-attenuation/tab1.html"
ELEMENTS = ((1, "H"), (6, "C"), (7, "N"), (8, "O"), (13, "Al"), (14, "Si"), (26, "Fe"), (29, "Cu"), (32, "Ge"),
            (53, "I"), (55, "Cs"), (74, "W"), (82, "Pb"), (92, "U"))
# Rows of XCOM's standard grid between 10 keV and 100 MeV (labels; the numbers used are those parsed from the page).
ENERGIES_MEV = (0.01, 0.015, 0.02, 0.03, 0.04, 0.05, 0.06, 0.08, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0,
                1.25, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0, 15.0, 20.0, 30.0, 40.0, 50.0, 60.0, 80.0, 100.0)
RELATIVE_ERROR = 0.01           # ours; the pages print no uncertainty (README, "Error model")
AVOGADRO_PER_MOL = 6.02214076e23   # exact in the SI (harness/constants.py has the same)
OFF_GRID_Z = (3, 20, 47, 79)


def xcom_rows(path):
    """Rows of an XCOM element page: (edge label or None, energy MeV, coherent, incoherent, photoelectric,
    pair in nuclear field, pair in electron field, total with coherent, total without), cm^2/g."""
    text = html.unescape(Path(path).read_text())
    table = text[text.index("<pre>"):text.index("</pre>")]
    rows = []
    for line in table.splitlines():
        match = re.match(r"^\s*(?:\d+\s+([KLMN]\d?)\s+)?((?:[\d.]+E[+-]\d+\s*){8})$", line)
        if match:
            rows.append((match.group(1), *[float(x) for x in match.group(2).split()]))
    return rows


def z_over_a(path):
    """{Z: Z/A} from Table 1 of Hubbell and Seltzer (the page lists Z, symbol, name, Z/A, I, density)."""
    text = re.sub(r"<[^>]+>", " ", html.unescape(Path(path).read_text()))
    found = {int(m.group(1)): float(m.group(2)) for m in re.finditer(
        r"\n\s*(\d+)\s*\n\s*[A-Z][a-z]?\s*\n(?:\s*\xa0\s*\n)?\s*[A-Za-z, ]+\n(?:\s*\xa0\s*\n)?\s*(0\.\d+)", text)}
    if len(found) != 92:
        raise ValueError(f"expected 92 elements in Table 1, parsed {len(found)}")
    return found


def per_electron(xcom_root, table_path):
    """{(Z, symbol): [(energy MeV, incoherent cross-section in barn per electron)]}"""
    ratios = z_over_a(table_path)
    out = {}
    for z, symbol in ELEMENTS:
        rows = xcom_rows(Path(xcom_root) / f"element_{z:02d}_{symbol}_cm2-per-g.html")
        values = []
        for energy in ENERGIES_MEV:
            matches = [row for row in rows if abs(row[1] - energy) < 1e-9 * energy]
            if not matches:
                raise ValueError(f"{symbol}: no row at {energy} MeV")
            values.append((matches[0][1], matches[0][3] / (AVOGADRO_PER_MOL * ratios[z]) * 1.0e24))
        out[(z, symbol)] = values
    return out


def build(ctx):
    data = per_electron(ctx.uploads(XCOM_DIR), ctx.uploads(Z_OVER_A_TABLE))
    cases = []
    for (z, symbol), values in data.items():
        targets = [round(value, 6) for _, value in values]
        cases.append({
            "id": symbol,
            "inputs": {"Z": z, "photon_energy_mev": [energy for energy, _ in values]},
            "targets": {"cross_section_b_per_electron": targets},
            "sigma": {"cross_section_b_per_electron": [round(RELATIVE_ERROR * value, 8) for value in targets]},
            "meta": {"element": symbol},
        })
    probes = [{"inputs": {"Z": z, "photon_energy_mev": [0.0662, 0.662, 6.13]}, "n": {"cross_section_b_per_electron": 3}} for z in OFF_GRID_Z]
    return {"cases": cases, "probe_inputs": probes}


if __name__ == "__main__":
    import math
    import sys
    uploads = Path.home() / "Uploads"
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from harness.constants import CONSTANTS
    c = {name: value[0] for name, value in CONSTANTS.items()}
    rest_mev = c["m_e"] * c["c"] ** 2 / c["eV"] / 1e6
    radius_squared_barn = (c["alpha"] * c["hbar"] / (c["m_e"] * c["c"])) ** 2 / 1e-28

    def klein_nishina(k):
        log = math.log1p(2 * k)
        return 2 * math.pi * ((1 + k) / k ** 2 * (2 * (1 + k) / (1 + 2 * k) - log / k) + log / (2 * k) - (1 + 3 * k) / (1 + 2 * k) ** 2)

    show = (0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1.0, 2.0, 5.0, 10.0, 20.0, 100.0)
    print("table / free-electron Klein-Nishina, at MeV:", " ".join(f"{e:7g}" for e in show))
    for (z, symbol), values in per_electron(uploads / XCOM_DIR, uploads / Z_OVER_A_TABLE).items():
        print(f"{symbol:>3} (Z = {z:2d})                           ", " ".join(
            f"{value / (radius_squared_barn * klein_nishina(energy / rest_mev)):7.4f}" for energy, value in values if energy in show))
