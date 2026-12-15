#!/usr/bin/env python3
"""Check that the numbers in data/gw170817_grb170817a.yaml are in the source PDF, and that the
eval's window reproduces the paper's published bound on the speed difference.

Run: python3 check_sources.py
"""
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_tools"))
import pdfcheck  # noqa: E402

PDF = "35_reference-pdfs-3/1710.05834_GW170817-GRB170817A-speed-of-gravity.pdf"
CHECKS = {
    "abstract / Sec. 4.1: observed delay": r"\(\+1\.74\s*\S?\s*0\.05\) s",
    "Sec. 4.1: distance used": r"D = 26 Mpc",
    "Sec. 4.1: emission window": r"SGRB signal was emitted 10 s",
    "Sec. 2: host distance": r"\(42\.9\s*\S?\s*3\.2\) Mpc",
    "Eq. (1): lower bound": r"- 3 \S 10-15",
    "Eq. (1): upper bound": r"\+ 7 \S 10-16",
}


def main():
    n = pdfcheck.require(PDF, CHECKS)
    d = yaml.safe_load((HERE / "data" / "gw170817_grb170817a.yaml").read_text())
    assert (d["arrival_delay_s"], d["arrival_delay_sigma_s"], d["distance_Mpc"]) == (1.74, 0.05, 26.0)
    assert d["emission_delay_window_s"] == [0.0, 10.0]
    import math
    light_time = d["distance_Mpc"] * 1e6 * (648000 / math.pi * 149597870700.0) / 299792458.0
    # dv/v = -lag; lag in [(t_min - dt)/T, (t_max - dt)/T]
    upper = d["arrival_delay_s"] / light_time
    lower = -(d["emission_delay_window_s"][1] - d["arrival_delay_s"]) / light_time
    print(f"{n} published numbers found in the PDF")
    print(f"window reproduces dv/v in [{lower:.2e}, {upper:.2e}]; paper: [-3e-15, +7e-16]")
    assert abs(lower / -3e-15 - 1) < 0.2 and abs(upper / 7e-16 - 1) < 0.2


if __name__ == "__main__":
    main()
