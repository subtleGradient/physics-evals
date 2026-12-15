"""Extract p p and pbar p total cross-sections from the PDG (COMPAS) data files.

Run from anywhere:  python3 extract.py
Reads   ~/Uploads/27_pdg-hadronic-cross-sections-rratio/hadronic-xsections/rpp2022-pp_total.dat
        ~/Uploads/27_pdg-hadronic-cross-sections-rratio/hadronic-xsections/rpp2022-pbarp_total.dat
Writes  data/sigma_tot.csv
Nothing is typed except the selection below.  sqrt(s) is computed from the tabulated laboratory
momentum with the beam and target masses printed in the file header (0.938270 GeV).
"""
import math
from pathlib import Path

SRC = Path.home() / "Uploads/27_pdg-hadronic-cross-sections-rratio/hadronic-xsections"
OUT = Path(__file__).resolve().parent / "data" / "sigma_tot.csv"

SELECTION = [("p", "rpp2022-pp_total.dat", 5.0, 100.0), ("pbar", "rpp2022-pbarp_total.dat", 5.0, 100.0)]

# Cosmic-ray points: sigma(p p) inferred from extensive air showers through a p-air cross-section
# and a Glauber-model conversion.  Model-dependent; never used.
COSMIC = ("HONDA 93", "BALTRUSAITIS 84", "ABREU 12", "ABBASI 15", "AIELLI 09")


def read(name):
    lines = (SRC / name).read_text(encoding="latin-1").splitlines()
    start = next(i for i, line in enumerate(lines) if line.strip().startswith("---"))
    beam_mass, target_mass = (float(x) for x in lines[start + 3].split()[:2])
    count = int(lines[start + 4])
    rows = []
    for number, line in enumerate(lines[start + 5:], start + 6):
        if not line.strip():
            continue
        p = line.split()
        plab = float(p[1])
        energy = math.sqrt(plab ** 2 + beam_mass ** 2)
        rows.append({"line": number, "sqrt_s": math.sqrt(beam_mass ** 2 + target_mass ** 2 + 2.0 * target_mass * energy),
                     "sigma": float(p[4]), "stat_plus": float(p[5]), "stat_minus": float(p[6]),
                     "sys_plus_pct": float(p[7]), "sys_minus_pct": float(p[8]), "ref": " ".join(p[9:])})
    assert len(rows) == count, (name, len(rows), count)
    return rows


lines = ["# Total cross-sections from the PDG 2022 data files; selection: " + "; ".join(
             f"{proj} {lo} <= sqrt(s)/GeV < {hi}" for proj, _, lo, hi in SELECTION),
         "# projectile: PDG Monte Carlo number (2212 p, -2212 pbar); target is the proton.",
         "# sigma_mb, stat_mb: millibarn; sys_pct: systematic uncertainty in percent of sigma.",
         "# Where the file gives unequal +/- uncertainties the larger is kept.",
         "projectile,sqrt_s_GeV,sigma_mb,stat_mb,sys_pct,reference,source_line"]
for projectile, name, lo, hi in SELECTION:
    code = {"p": 2212, "pbar": -2212}[projectile]
    for r in read(name):
        if not lo <= r["sqrt_s"] < hi or r["ref"].startswith(COSMIC):
            continue
        lines.append(f"{code},{r['sqrt_s']:.6g},{r['sigma']},{max(r['stat_plus'], r['stat_minus'])},"
                     f"{max(r['sys_plus_pct'], r['sys_minus_pct'])},\"{r['ref']}\",{r['line']}")
OUT.parent.mkdir(exist_ok=True)
OUT.write_text("\n".join(lines) + "\n")
print(len(lines) - 5, "points written to", OUT)
