"""Extract the continuum windows of R = sigma(e+e- -> hadrons)/sigma_pt from the PDG compilation.

Run from anywhere:  python3 extract.py
Reads   ~/Uploads/27_pdg-hadronic-cross-sections-rratio/hadronic-xsections/rpp2022-hadronicrpp_page1001.dat
Writes  data/r_continuum.csv
Nothing is typed except the window edges and the one unit quirk documented below and in SOURCES.md.
"""
import re
from pathlib import Path

SRC = Path.home() / "Uploads/27_pdg-hadronic-cross-sections-rratio/hadronic-xsections/rpp2022-hadronicrpp_page1001.dat"
OUT = Path(__file__).resolve().parent / "data" / "r_continuum.csv"

# Windows in sqrt(s) [GeV], chosen from the spectroscopy alone (see SOURCES.md):
WINDOWS = [("uds", 2.0, 3.0),        # above the phi(1680)/rho(1700) region, below the J/psi (3.097 GeV)
           ("udsc", 5.0, 9.3),       # above psi(4415) and its tail, below the Upsilon(1S) (9.460 GeV)
           ("udscb", 12.0, 65.0)]    # above Upsilon(11020), below the Z resonance region

# In this file the 'sys(ptp,%)' column of the KEDR 2018 entries holds the absolute systematic
# uncertainty of R (0.04-0.16), not a percentage: 0.05% would be 40 times smaller than any R
# measurement has achieved, and 0.05/2.2 = 2.3% is the size KEDR reports.
ABSOLUTE_PTP = {"ANASHIN 18A"}

POINT = re.compile(r"\s*([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+\+([\d.]+)\s+-([\d.]+)\s+([\d.]+)\s+"
                   r"'(.{15})'\s+'(.{15})'\s+([+-]?[\d.]+)\s+([+-]?[\d.]+)\s+'")
MORE = re.compile(r"\s+([+-]?[\d.]+)\s+([+-]?[\d.]+)\s+'")

rows, current = [], None
for number, line in enumerate(SRC.read_text(encoding="latin-1").splitlines(), 1):
    if line.startswith("*") or not line.strip():
        continue
    m = POINT.match(line)
    if m:
        current = {"line": number, "E": float(m[1]), "R": float(m[4]), "stat_plus": float(m[5]),
                   "stat_minus": float(m[6]), "norm_pct": float(m[7]), "code": m[8].strip(), "ref": m[9].strip(),
                   "ptp": [(abs(float(m[10])), abs(float(m[11])))]}
        rows.append(current)
        continue
    m = MORE.match(line)                 # continuation line: one more point-to-point systematic
    if m and current is not None:
        current["ptp"].append((abs(float(m[1])), abs(float(m[2]))))
    else:
        raise SystemExit(f"unparsed line {number}: {line[:100]}")
assert len(rows) == 1400, len(rows)      # the file header says '1400 points'

lines = ["# R = sigma(e+e- -> hadrons)/sigma_pt in three continuum windows.  Source: " + SRC.name,
         "# window edges (GeV): " + "; ".join(f"{name} [{lo}, {hi}]" for name, lo, hi in WINDOWS),
         "# stat: absolute; norm_pct: normalisation uncertainty in percent, common to one experiment code;",
         "# ptp_abs: point-to-point systematic, absolute, quadrature sum of all entries for the point",
         "# (percent entries times R; for " + ", ".join(sorted(ABSOLUTE_PTP)) + " the entries are absolute already).",
         "window,sqrt_s_GeV,R,stat,norm_pct,ptp_abs,experiment,reference,source_line"]
for name, lo, hi in WINDOWS:
    for r in rows:
        if not lo <= r["E"] <= hi:
            continue
        assert r["stat_plus"] == r["stat_minus"], r
        ptp = sum(max(a, b) ** 2 for a, b in r["ptp"]) ** 0.5
        ptp_abs = ptp if r["code"] in ABSOLUTE_PTP else ptp / 100.0 * r["R"]
        lines.append(f"{name},{r['E']},{r['R']},{r['stat_plus']},{r['norm_pct']},{ptp_abs:.5g},"
                     f"{r['code']},\"{r['ref']}\",{r['line']}")
OUT.parent.mkdir(exist_ok=True)
OUT.write_text("\n".join(lines) + "\n")
print(len(lines) - 6, "points written to", OUT)
