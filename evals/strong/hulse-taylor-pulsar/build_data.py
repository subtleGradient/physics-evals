#!/usr/bin/env python3
"""Write data/system.yaml for PSR B1913+16 from the numbers published by Weisberg & Huang (2016).

Every number below was read from the 'pdftotext -layout' rendering of the PDF; the patterns in
CHECKS must match that rendering, so a transcription error fails here.  Run: python3 build_data.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_tools"))
import pdfcheck  # noqa: E402

PDF = "38_reference-pdfs-4-invalidation-suite/1606.02744_Weisberg-Huang-PSR-B1913+16.pdf"
KRAMER = "38_reference-pdfs-4-invalidation-suite/2112.06795_Kramer-double-pulsar-strong-field.pdf"

CHECKS = {
    "Table 2: x": r"x ≡ a1 sin i \(s\)[ .]*2\.341776\(2\)",
    "Table 2: e": r"e [ .]*0\.6171340\(4\)",
    "Table 2: Pb": r"Pb \(d\)[ .]*0\.322997448918\(3\)",
    "Table 2: omega-dot": r"\(deg / yr\)[ .]*4\.226585\(4\)",
    "Table 2: gamma": r"γ \(ms\)[ .]*0\.004307\(4\)",
    "Table 2: Pb-dot observed": r"−2\.423\(1\) ×10−12",
    "Sec. 4.1: Galactic term": r"= −\(0\.025 ± 0\.004\) × 10−12",
    "Sec. 4.1: intrinsic Pb-dot": r"−\(2\.398 ± 0\.004\) × 10−12",
    "Table 2: s upper error": r"\+0\.10",
    "Table 2: s": r"s [ .]*0\.68−0\.06",
    "Table 2: r upper error": r"\+2\.7",
    "Table 2: r": r"r \(µs\)[ .]*9\.6−3\.5",
    "abstract: masses, which fix the unit of gamma": r"1\.438 ± 0\.001 M\S* and 1\.390 ± 0\.001 M",
}
CHECKS_KRAMER = {"footnote: nominal solar mass parameter": r"\(GM\S*\)N ≡ 1\.3271244 × 1026 cm3 s−2"}

YAML = """# PSR B1913+16 (Hulse-Taylor binary pulsar).  Written by ../build_data.py; provenance in ../SOURCES.md.
# Source: J. M. Weisberg and Y. Huang, ApJ 829 (2016) 55, arXiv:1606.02744, Table 2 and Sec. 4.1.
gm_sun_nominal_m3_s2: 1.3271244e+20     # IAU 2015 nominal value; only sets the unit of the reported masses
keplerian:
  Pb_day: 0.322997448918      # (3) in the last digit
  e: 0.6171340                # (4)
  x_s: 2.341776               # (2)
observables:
  - {name: omega_dot, value: 4.226585, sigma_plus: 0.000004, sigma_minus: 0.000004, unit: "deg/yr"}
  # Table 2 prints 'gamma (ms) 0.004307(4)': the number is in seconds (4.307 ms), as the masses in the abstract require.
  - {name: gamma, value: 4.307, sigma_plus: 0.004, sigma_minus: 0.004, unit: "ms"}
  # intrinsic = observed -2.423(1)e-12 minus Galactic/kinematic -0.025(4)e-12, as published (Eq. 15)
  - {name: pb_dot, value: -2.398e-12, sigma_plus: 0.004e-12, sigma_minus: 0.004e-12, unit: "s/s"}
  - {name: shapiro_s, value: 0.68, sigma_plus: 0.10, sigma_minus: 0.06, unit: "1"}
  - {name: shapiro_r, value: 9.6, sigma_plus: 2.7, sigma_minus: 3.5, unit: "us"}
"""


def main():
    n = pdfcheck.require(PDF, CHECKS) + pdfcheck.require(KRAMER, CHECKS_KRAMER)
    assert abs((-2.423) - (-0.025) - (-2.398)) < 1e-9
    (HERE / "data").mkdir(exist_ok=True)
    (HERE / "data" / "system.yaml").write_text(YAML, encoding="utf-8")
    print(f"{n} published numbers found in the PDFs; wrote data/system.yaml")


if __name__ == "__main__":
    main()
