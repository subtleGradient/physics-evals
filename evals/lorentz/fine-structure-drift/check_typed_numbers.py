"""Find every typed number of data/constants-drift/will2014_table1.yaml in the text of the PDF.

    python3 evals/lorentz/fine-structure-drift/check_typed_numbers.py
"""
import os
import subprocess
import sys
import unicodedata
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
UPLOADS = Path(os.environ.get("PE_UPLOADS", Path.home() / "Uploads"))
PDF = UPLOADS / "03a_arxiv-gravity-tests-lorentz-extra-dims" / "scalar-tensor-horndeski" / "rev__1403.7377.pdf"


def pages(layout):
    command = ["pdftotext"] + (["-layout"] if layout else []) + [str(PDF), "-"]
    text = subprocess.run(command, capture_output=True, text=True, check=True).stdout
    return [unicodedata.normalize("NFC", " ".join(page.split())) for page in text.split("\f")]


def main():
    d = yaml.safe_load((ROOT / "data/constants-drift/will2014_table1.yaml").read_text(encoding="utf-8"))
    rows = {row["id"]: row for row in d["fine_structure_constant"]}
    other = d["other_constants"]
    layout, plain = pages(True), pages(False)
    # (text, page, string as printed, typed value, value the printed string stands for)
    checks = [
        (layout, 15, "Fine structure constant < 1.3 × 10−16 0 Clock comparisons", [rows["clock-comparisons"]["limit_per_yr"]] + rows["clock-comparisons"]["redshift"], [1.3e-16, 0, 0]),
        (layout, 15, "< 0.5 × 10−16 0.15 Oklo Natural Reactor", [rows["oklo-natural-reactor"]["limit_per_yr"]] + rows["oklo-natural-reactor"]["redshift"], [0.5e-16, 0.15, 0.15]),
        (layout, 15, "< 3.4 × 10−16 0.45 Re decay in meteorites", [rows["rhenium-187-meteorites"]["limit_per_yr"]] + rows["rhenium-187-meteorites"]["redshift"], [3.4e-16, 0.45, 0.45]),
        (layout, 15, "(6.4 ± 1.4) × 10−16 0.2 – 3.7 Spectra in distant quasars", rows["quasar-spectra-webb"]["value_per_yr"] + rows["quasar-spectra-webb"]["redshift"], [6.4e-16, 1.4e-16, 0.2, 3.7]),
        (layout, 15, "< 1.2 × 10−16 0.4 – 2.3 Spectra in distant quasars", [rows["quasar-spectra-others"]["limit_per_yr"]] + rows["quasar-spectra-others"]["redshift"], [1.2e-16, 0.4, 2.3]),
        (layout, 16, "gave α̇EM /αEM = (−0.6 ± 0.6) × 10−16 yr−1 [344]", rows["quasar-spectra-others"]["value_per_yr"], [-0.6e-16, 0.6e-16]),
        (layout, 16, "∆αEM /αEM = (−0.72 ± 0.18) × 10−5", None, None),
        (layout, 16, "(6.4 ± 1.4) × 10−16 yr−1 (assuming a linear drift with time)", None, None),
        (layout, 15, "< 6 × 10−16 yr−1", None, None),
        (layout, 15, "< 2.3 × 10−16 yr−1", None, None),
        (layout, 15, "< 1.3 × 10−16 yr−1", None, None),
        (layout, 16, "1.8 billion years ago", None, None),
        (layout, 16, "at the level of around 5 × 10−17 yr−1", None, None),
        (layout, 16, "(4.5 billion years old) gave the bound α̇EM /αEM < 3.4 × 10−16 yr−1", None, None),
        (layout, 15, "< 1 × 10−11 0.15 Oklo Natural Reactor", other["weak_interaction_constant"][0]["limit_per_yr"], 1e-11),
        (layout, 15, "< 5 × 10−12 109 Big Bang nucleosynthesis", other["weak_interaction_constant"][1]["limit_per_yr"], 5e-12),
        (layout, 15, "e-p mass ratio < 3.3 × 10−15 0 Clock comparisons", other["electron_proton_mass_ratio"][0]["limit_per_yr"], 3.3e-15),
        (layout, 15, "< 3 × 10−15 2.6 – 3.0 Spectra in distant quasars", [other["electron_proton_mass_ratio"][1]["limit_per_yr"]] + other["electron_proton_mass_ratio"][1]["redshift"], [3e-15, 2.6, 3.0]),
        (plain, 48, "H0 = 73 ± 3 km s−1 Mpc−1 = 7.4 × 10−11 yr−1", d["hubble_constant_km_s_mpc"] + [d["hubble_rate_per_yr"]], [73, 3, 7.4e-11]),
    ]

    def close(a, b):
        if isinstance(a, list):
            return len(a) == len(b) and all(close(x, y) for x, y in zip(a, b))
        return abs(a - b) <= 1e-9 * max(abs(a), abs(b))

    bad = 0
    for text, page, printed, typed, expected in checks:
        found = unicodedata.normalize("NFC", printed) in text[page - 1]
        same = typed is None or close(typed, expected)
        if not (found and same):
            bad += 1
            print(f"MISMATCH p.{page}: {printed!r} found={found} typed={typed!r} expected={expected!r}")
    print(f"{len(checks) - bad} of {len(checks)} entries found as printed on the stated page with the typed value")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
