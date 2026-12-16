"""Find every typed number of data/eotwash-short-range/limits.yaml in the text extracted from the PDFs.

    python3 evals/gravity/short-range-inverse-square/check_typed_numbers.py

Needs pdftotext and the uploads root (PE_UPLOADS or ~/Uploads).  Each entry is (paper, page, the string
as the paper prints it, the value in the YAML that it must equal)."""
import os
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
UPLOADS = Path(os.environ.get("PE_UPLOADS", Path.home() / "Uploads"))
FOLDER = UPLOADS / "03b_arxiv-gravity-tests-lorentz-extra-dims" / "extra-dimensions"


def pages(pdf):
    text = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    return [" ".join(page.split()) for page in text.split("\f")]


def main():
    data = yaml.safe_load((ROOT / "data/eotwash-short-range/limits.yaml").read_text(encoding="utf-8"))
    k, l = data["kapner2007"], data["lee2020"]
    checks = [
        ("crit__hep-ph_0611184.pdf", 1, "between 9.53 mm and 55 µm, probing", (k["separation_m"]["max"], 9.53e-3)),
        ("crit__hep-ph_0611184.pdf", 1, "between 9.53 mm and 55 µm", (k["separation_m"]["min"], 55e-6)),
        ("crit__hep-ph_0611184.pdf", 4, "gave χ2 = 407 for ν = 421", (k["newtonian_fit"]["chi2"], 407)),
        ("crit__hep-ph_0611184.pdf", 4, "for ν = 421 degrees", (k["newtonian_fit"]["dof"], 421)),
        ("crit__hep-ph_0611184.pdf", 4, "improved the χ2 by 3.5 for α = −0.0037, λ = 2 mm", (k["best_yukawa"]["alpha"], -0.0037)),
        ("crit__hep-ph_0611184.pdf", 4, "by 3.5 for", (k["best_yukawa"]["delta_chi2"], 3.5)),
        ("crit__hep-ph_0611184.pdf", 4, "λ = 2 mm", (k["best_yukawa"]["range_m"], 2e-3)),
        ("crit__hep-ph_0611184.pdf", 4, "(|α| = 1) Yukawa interaction must have λ ≤ 56 µm", (k["limits_95"][0]["range_m"], 56e-6)),
        ("crit__hep-ph_0611184.pdf", 4, "gravitational-strength (|α| = 1)", (k["limits_95"][0]["alpha_abs_max"], 1.0)),
        ("crit__hep-ph_0611184.pdf", 4, "interaction with α = 8/3 and λ = R", (k["limits_95"][1]["alpha_abs_max_fraction"], [8, 3])),
        ("crit__hep-ph_0611184.pdf", 4, "95%-confidence upper bound of R ≤ 44 µm", (k["limits_95"][1]["range_m"], 44e-6)),
        ("crit__hep-ph_0611184.pdf", 4, "M∗ ≥ 3.2 TeV", (k["quoted_not_scored"]["unification_mass_two_extra_dimensions_tev"], 3.2)),
        ("crit__2002.11761.pdf", 1, "separations between 52 µm and 3.0 mm", (l["separation_m"]["min"], 52e-6)),
        ("crit__2002.11761.pdf", 1, "52 µm and 3.0 mm", (l["separation_m"]["max"], 3.0e-3)),
        ("crit__2002.11761.pdf", 1, "Yukawa interactions to ranges < 38.6 µm", (l["limits_95"][0]["range_m"], 38.6e-6)),
        ("crit__2002.11761.pdf", 4, "χ2 = 275.0 with ν = 285", (l["newtonian_fit"]["chi2"], 275.0)),
        ("crit__2002.11761.pdf", 4, "with ν = 285", (l["newtonian_fit"]["dof"], 285)),
        ("crit__2002.11761.pdf", 4, "66 assumed values of λ between 5 µm and 9 mm", (l["scan"]["ranges"], 66)),
        ("crit__2002.11761.pdf", 4, "between 5 µm and 9 mm", (l["scan"]["range_min_m"], 5e-6)),
        ("crit__2002.11761.pdf", 4, "5 µm and 9 mm", (l["scan"]["range_max_m"], 9e-3)),
        ("crit__2002.11761.pdf", 4, "2σ level (∆χ2 = 6.2)", (l["scan"]["two_sigma_delta_chi2"], 6.2)),
        ("crit__2002.11761.pdf", 5, "the best fit ∆χ2 = 3.3 occurred for λ = 7.1µm", (l["best_yukawa"]["range_m"], 7.1e-6)),
        ("crit__2002.11761.pdf", 5, "∆χ2 = 3.3", (l["best_yukawa"]["delta_chi2"], 3.3)),
        ("crit__2002.11761.pdf", 5, "Yukawa interaction must have λ < 38.6 µm", (l["limits_95"][0]["range_m"], 38.6e-6)),
        ("crit__2002.11761.pdf", 5, "toroidal radius less than 30 µm", (l["quoted_not_scored"]["largest_extra_dimension_toroidal_radius_m"], 30e-6)),
        ("crit__2002.11761.pdf", 5, "must be greater than 5.1 meV and 7.1 TeV", (l["quoted_not_scored"]["dilaton_or_heavy_graviton_mass_mev"], 5.1)),
        ("crit__2002.11761.pdf", 5, "5.1 meV and 7.1 TeV", (l["quoted_not_scored"]["radion_unification_mass_tev"], 7.1)),
    ]
    cache, bad = {}, 0
    for pdf, page, printed, (typed, expected) in checks:
        if pdf not in cache:
            cache[pdf] = pages(FOLDER / pdf)
        found = printed in cache[pdf][page - 1]
        same = typed == expected or (isinstance(typed, float) and abs(typed - expected) <= 1e-12 * abs(expected))
        if not (found and same):
            bad += 1
            print(f"MISMATCH {pdf} p.{page}: {printed!r} found={found} typed={typed!r} expected={expected!r}")
    print(f"{len(checks) - bad} of {len(checks)} typed entries found as printed on the stated page")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
