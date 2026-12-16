"""Find every typed number of data/lhaaso-grb221009a/liv.yaml in the text of the PDF, and check that the typed
limits on eta reproduce the printed limits on the energy scale.

    python3 evals/lorentz/vacuum-dispersion-lhaaso/check_typed_numbers.py
"""
import math
import os
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
UPLOADS = Path(os.environ.get("PE_UPLOADS", Path.home() / "Uploads"))
PDF = UPLOADS / "03a_arxiv-gravity-tests-lorentz-extra-dims" / "lorentz-violating-qg" / "crit__2402.06009.pdf"


def pages(layout):
    command = ["pdftotext"] + (["-layout"] if layout else []) + [str(PDF), "-"]
    text = subprocess.run(command, capture_output=True, text=True, check=True).stdout
    return [" ".join(page.split()) for page in text.split("\f")]


def fmt(value):
    return str(value).replace("-", "−")


def main():
    d = yaml.safe_load((ROOT / "data/lhaaso-grb221009a/liv.yaml").read_text(encoding="utf-8"))
    plain, layout = pages(False), pages(True)
    e = d["eta"]
    # The two rows as the paper prints them (trailing zeros kept); their values must equal the YAML's.
    row1, row2 = "−0.18 0.06 0.20 −0.11 0.003 0.12 −0.12 0.11", "−0.47 0.25 0.66 −0.31 0.01 0.32 −0.30 0.29"
    for row, name in ((row1, "eta_1"), (row2, "eta_2")):
        typed = e["ccf"][name] + e["ml_minos"][name] + e["ml_calibrated"][name]
        assert [float(v.replace("−", "-")) for v in row.split()] == typed, (name, typed)
    q = d["energy_scale_limits_95"]
    row3 = " ".join(str(v) for m in ("ccf", "ml_minos", "ml_calibrated") for v in q["e_qg_1_1e20_gev"][m])
    row4 = " ".join(str(v) for m in ("ccf", "ml_minos", "ml_calibrated") for v in q["e_qg_2_1e11_gev"][m])
    checks = [
        (plain, 3, f"redshift z = {d['redshift']}"),
        (plain, 3, "more than 64,000 photons in the energy range of 0.2–7 TeV"),
        (plain, 3, "within the first 4000 s"),
        (plain, 2, f"H0 = {d['cosmology']['hubble_constant_km_s_mpc']} km s−1 Mpc−1"),
        (plain, 2, f"m = {d['cosmology']['omega_m']}"),
        (plain, 2, "1.22 × 1019 GeV"),
        (plain, 2, "η2 = 10−15 × sEPl"),
        (layout, 6, "η1 " + row1),
        (layout, 6, "η2 " + row2),
        (layout, 6, "GeV] " + row3),
        (layout, 6, "GeV] " + row4),
        (plain, 5, f"best-fit values are η1 = {d['ml_raw_best_fit']['eta_1']} and η2 = {d['ml_raw_best_fit']['eta_2']:.2f}"),
        (plain, 5, f"η1,bias = {d['ml_bias']['eta_1']} and η2,bias = {d['ml_bias']['eta_2']}"),
        (plain, 5, "enlarge the η1 limits by 18% (12%) in subluminal (superluminal)"),
        (plain, 5, "η2 limits would be reduced by 6% (5%) in subluminal (superluminal)"),
    ]
    bad = 0
    for text, page, printed in checks:
        if printed not in text[page - 1]:
            bad += 1
            print(f"MISMATCH p.{page}: {printed!r} not found")
    print(f"{len(checks) - bad} of {len(checks)} typed entries found as printed on the stated page")
    # Consistency: E_QG,1 = E_Pl/|eta_1| and E_QG,2 = E_Pl/sqrt(1e15 |eta_2|) against the printed limits.
    planck = d["planck_energy_gev"]
    for method in ("ccf", "ml_minos", "ml_calibrated"):
        lo1, hi1 = e[method]["eta_1"][0], e[method]["eta_1"][-1]
        lo2, hi2 = e[method]["eta_2"][0], e[method]["eta_2"][-1]
        ours1 = [planck / abs(lo1) / 1e20, planck / abs(hi1) / 1e20]
        ours2 = [planck / math.sqrt(abs(lo2) / d["eta_2_scale"]) / 1e11, planck / math.sqrt(abs(hi2) / d["eta_2_scale"]) / 1e11]
        print(f"  {method:14s} E_QG,1 [1e20 GeV] from eta: {ours1[0]:.2f} {ours1[1]:.2f}  printed: {q['e_qg_1_1e20_gev'][method]}"
              f"   E_QG,2 [1e11 GeV] from eta: {ours2[0]:.2f} {ours2[1]:.2f}  printed: {q['e_qg_2_1e11_gev'][method]}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
