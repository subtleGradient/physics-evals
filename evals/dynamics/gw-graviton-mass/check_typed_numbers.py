"""Find every typed number of data/lvk-gwtc3-dispersion/table7.yaml in the text of the PDF.

    python3 evals/dynamics/gw-graviton-mass/check_typed_numbers.py
"""
import os
import subprocess
import unicodedata
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
UPLOADS = Path(os.environ.get("PE_UPLOADS", Path.home() / "Uploads"))
PDF = UPLOADS / "03a_arxiv-gravity-tests-lorentz-extra-dims" / "massive-bimetric-gravity" / "test__2112.06861.pdf"


def pages(layout):
    command = ["pdftotext"] + (["-layout"] if layout else []) + [str(PDF), "-"]
    text = subprocess.run(command, capture_output=True, text=True, check=True).stdout
    return [unicodedata.normalize("NFC", " ".join(page.split())) for page in text.split("\f")]


def main():
    d = yaml.safe_load((ROOT / "data/lvk-gwtc3-dispersion/table7.yaml").read_text(encoding="utf-8"))
    plain, layout = pages(False), pages(True)
    # The two rows as the paper prints them; their values must equal the YAML's.
    printed_rows = {
        "gwtc2": "GWTC-2 3.09 1.75 1.37 66 0.46 0.28 66 1.00 0.52 79 3.35 1.47 83 1.74 2.43 31 1.08 2.17 17 0.76 1.57 12 0.64 0.88 25",
        "gwtc3_43_events": "GWTC-3 (43 events) 2.42 1.88 0.89 86 0.51 0.19 91 1.16 0.32 96 3.69 0.93 98 1.16 2.95 13 0.66 2.33 2 0.45 1.16 7 0.30 0.74 15",
    }
    bad = 0
    for name, printed in printed_rows.items():
        numbers = [float(v) for v in printed.replace("GWTC-2", "").replace("GWTC-3 (43 events)", "").split()]
        typed = [d["rows"][name]["graviton_mass_1e-23_ev"]] + [float(v) for triple in d["rows"][name]["bounds"] for v in triple]
        if numbers != typed or printed not in layout[23]:
            bad += 1
            print(f"MISMATCH Table VII row {name}: found={printed in layout[23]} same={numbers == typed}")
    units = "[10−45 ] [%] [10−38 ] [%] [10−32 ] [%] [10−26 ] [%] [10−14 ] [%] [10−8 ] [%] [10−2 ] [%] [104 ] [%]"
    typed_units = " ".join(f"[10{'−' if e < 0 else ''}{abs(e)} ] [%]" if e < 0 else f"[10{e} ] [%]" for e in d["unit_log10"])
    checks = [
        (layout, 24, units),
        (layout, 24, "|Ā0 | |Ā0.5 | |Ā1 | |Ā1.5 | |Ā2.5 | |Ā3 | |Ā3.5 | |Ā4 |"),
        (layout, 24, "The < and > labels denote the bounds on |Āα | for Aα > 0 and Aα < 0 respectively"),
        (layout, 24, "QGR = P(Aα < 0)"),
        (plain, 22, "E 2 = p2 c2 + Aα pα cα"),
        (plain, 23, "all 43 selected events (31 events from pre-O3b and 12 O3b events)"),
        (plain, 23, "mg ≤ 2.42 × 10−23 eV/c2"),
        (plain, 23, "Solar System bound of 3.16 × 10−23 eV/c2"),
        (plain, 23, "eight discrete values of α between 0 and 4 with a step of 0.5 excluding α = 2"),
        (plain, 23, "GW200219 094415 and GW200225 060421 as having the strongest impact in biasing the combined posterior"),
    ]
    if typed_units != units:
        bad += 1
        print(f"MISMATCH units: typed {typed_units!r}")
    if d["alpha"] != [0, 0.5, 1, 1.5, 2.5, 3, 3.5, 4] or d["graviton_mass_bound_90_ev"] != 2.42e-23 or d["solar_system_bound_ev"] != 3.16e-23 \
            or d["events"] != {"total": 43, "before_o3b": 31, "o3b": 12}:
        bad += 1
        print("MISMATCH scalars")
    for text, page, printed in checks:
        if unicodedata.normalize("NFC", printed) not in text[page - 1]:
            bad += 1
            print(f"MISMATCH p.{page}: {printed!r} not found")
    total = len(checks) + len(printed_rows) + 2
    print(f"{total - bad} of {total} entries found as printed on the stated page with the typed values")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
