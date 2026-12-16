#!/usr/bin/env python3
"""Extract the two tables of m/e from the Wikisource transcription of J. J. Thomson, "Cathode Rays",
Philosophical Magazine (5) 44, 293-316 (1897), to thomson1897_tables.csv.

Run from the repository root:  python3 data/tabletop-originals/extract_thomson1897.py [uploads root]
Nothing is typed by hand.  The script also recomputes m/e from the other printed columns of each row
and prints the rows where the printed value differs by more than 15 percent (transcription check).
"""
import csv
import html
import re
import sys
from pathlib import Path

UPLOADS = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / "Uploads"
SOURCE = UPLOADS / "20_wikisource-original-papers" / "Cathode_Rays.html"
HERE = Path(__file__).parent


def number(text):
    """'.57 ×10-7' -> 5.7e-08; '4.60×1011' -> 4.6e11; '1×1010' -> 1e10; '230' -> 230.0; '8/110' -> 8/110."""
    text = text.replace("\u2212", "-").replace(" ", "")
    if "/" in text:
        top, bottom = text.split("/")
        return float(top) / float(bottom)
    match = re.fullmatch(r"([0-9.]+)×10(-?[0-9]+)", text)
    if match:
        return float(f"{float(match.group(1))}e{int(match.group(2))}")
    return float(text)


def rows_of(table_html):
    rows = []
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", table_html, flags=re.S):
        cells = [html.unescape(re.sub(r"<[^>]+>", "", cell)).replace("\xa0", " ").strip()
                 for cell in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, flags=re.S)]
        if cells:
            rows.append(cells)
    return rows


def main():
    page = SOURCE.read_text(encoding="utf-8")
    tables = re.findall(r"<table.*?</table>", page, flags=re.S)
    first = next(t for t in tables if "Value of W/Q" in re.sub(r"<[^>]+>", "", t))
    second = next(t for t in tables if "Carbonic acid" in t and "Value of W/Q" not in re.sub(r"<[^>]+>", "", t))
    out = []
    apparatus = None
    for cells in rows_of(first):
        if len(cells) == 1 and cells[0].startswith("Tube"):
            apparatus = "tube-" + cells[0].strip(". ").split()[-1]
            continue
        if len(cells) == 5 and apparatus and not cells[0].startswith("Gas"):
            gas = cells[0].strip(". ").lower()
            # one cell of the transcription reads '1.80× 1212' where every neighbour is of the form a×10^b: read as 1.80×10^12
            w_over_q = number(cells[1].replace("× 1212", "×1012"))
            out.append({"method": "heat-and-magnetic-deflection", "apparatus": apparatus, "gas": gas,
                        "w_over_q_erg_per_emu": w_over_q, "h_rho_gauss_cm": number(cells[2]),
                        "m_over_e_g_per_emu": number(cells[3]), "v_cm_s": number(cells[4]),
                        "theta": "", "h_gauss": "", "f_emu": "", "l_cm": ""})
    for cells in rows_of(second):
        if len(cells) == 7 and not cells[0].startswith("Gas"):
            out.append({"method": "electric-and-magnetic-deflection", "apparatus": "deflection-tube", "gas": cells[0].strip(". ").lower(),
                        "w_over_q_erg_per_emu": "", "h_rho_gauss_cm": "",
                        "m_over_e_g_per_emu": number(cells[5]), "v_cm_s": number(cells[6]),
                        "theta": round(number(cells[1]), 6), "h_gauss": number(cells[2]), "f_emu": number(cells[3]), "l_cm": number(cells[4])})
    with open(HERE / "thomson1897_tables.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(out[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(out)
    print(len(out), "rows")
    for row in out:
        if row["method"].startswith("heat"):
            recomputed = row["h_rho_gauss_cm"] ** 2 / (2.0 * row["w_over_q_erg_per_emu"])       # m/e = I^2 Q / 2W
        else:
            recomputed = row["h_gauss"] ** 2 * row["l_cm"] / (row["f_emu"] * row["theta"])      # m/e = H^2 l / (F theta)
        if abs(recomputed / row["m_over_e_g_per_emu"] - 1.0) > 0.15:
            print("  check:", row["apparatus"], row["gas"], "printed", row["m_over_e_g_per_emu"], "recomputed %.3g" % recomputed)


if __name__ == "__main__":
    main()
