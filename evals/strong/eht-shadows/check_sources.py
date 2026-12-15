#!/usr/bin/env python3
"""Check that the numbers in data/shadows.yaml are in the source PDFs.

Run: python3 check_sources.py
"""
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_tools"))
import pdfcheck  # noqa: E402

M87 = "38_reference-pdfs-4-invalidation-suite/1906.11243_EHT-M87-paper-VI-shadow-mass.pdf"
SGRA = "35_reference-pdfs-3/2311.09484_EHT-SgrA-paper-VI-black-hole-metric.pdf"
PSALTIS = "38_reference-pdfs-4-invalidation-suite/2010.01055_Psaltis-M87-shadow-GR-test.pdf"
CHECKS_M87 = {
    "Sec. 9.5: delta, stellar-dynamics prior": r"δ\W?=\W?−0\.01\W?±\W?0\.17",
    "Sec. 9.5: delta, gas-dynamics prior": r"δ\W?=\W?0\.78\W?±\W?0\.3",
    "Table 9: theta_dyn stellar (value and lower error)": r"3\.62-\s?0\.34\s+Gebhardt et al\. \(2011\)",
    "Table 9: theta_dyn gas (value and lower error)": r"2\.05-\s?0\.16\s+Walsh et al\. \(2013\)",
    "Sec. 8: adopted distance": r"D = 16\.8-",
}
CHECKS_SGRA = {
    "Sec. 5 text: delta, Keck": r"δ = −0\.04\+0\.09\s+−0\.10 \(Keck\)",
    "Sec. 5 text: delta, VLTI (upper)": r"δ = −0\.08\+0\.09",
    "Sec. 5 text: delta, VLTI (lower)": r"−0\.09 \(VLTI\)",
    "Table 2: eht-imaging row, VLTI, GRMHD": r"VLT\(I\)\s+−0\.08\+0\.09",
    "Table 2: eht-imaging row, Keck, GRMHD": r"imaging\s+Keck\s+−0\.04\+0\.09",
    "Sec. 2: theta_g VLTI": r"θg = \(5\.125 ± 0\.009 ± 0\.020\) µas",
    "Sec. 2: theta_g Keck": r"θg = \(4\.92 ± 0\.03 ± 0\.01\) µas",
    "Sec. 2: R0 VLTI and Keck": r"R0 = \(7935 ± 50 ± 32\) pc and R0 = \(8277 ± 9 ± 33\) pc",
    "Eq. (1): definition of delta": r"αc \(1 \+ δ\) 6\s+3 θg",
}
CHECKS_PSALTIS = {"17 per cent statement": r"to within ∼ 17% at the 68-percentile level"}


def main():
    n = pdfcheck.require(M87, CHECKS_M87) + pdfcheck.require(SGRA, CHECKS_SGRA) + pdfcheck.require(PSALTIS, CHECKS_PSALTIS)
    d = yaml.safe_load((HERE / "data" / "shadows.yaml").read_text())
    m87, sgra = d["objects"]
    assert (m87["priors"][0]["delta"], m87["priors"][0]["delta_plus"]) == (-0.01, 0.17)
    assert [p["delta"] for p in sgra["priors"]] == [-0.08, -0.04]
    print(f"{n} published numbers found in the PDFs")


if __name__ == "__main__":
    main()
