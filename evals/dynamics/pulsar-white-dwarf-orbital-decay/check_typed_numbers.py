"""Find every typed number of data/pulsar-white-dwarf/binaries.yaml in the text of the two PDFs.

    python3 evals/dynamics/pulsar-white-dwarf-orbital-decay/check_typed_numbers.py

Each check is (paper, page, string as printed, value in the YAML, value the printed string stands for)."""
import os
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
UPLOADS = Path(os.environ.get("PE_UPLOADS", Path.home() / "Uploads")) / "03a_arxiv-gravity-tests-lorentz-extra-dims"
PDFS = {"gupta": UPLOADS / "einstein-aether" / "test__2104.04596.pdf",
        "will": UPLOADS / "scalar-tensor-horndeski" / "rev__1403.7377.pdf"}


def pages(pdf):
    text = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    return [" ".join(page.split()) for page in text.split("\f")]


def main():
    d = yaml.safe_load((ROOT / "data/pulsar-white-dwarf/binaries.yaml").read_text(encoding="utf-8"))
    s, w, e = d["systems"], d["will2014"], d["eccentricity"]
    checks = [
        ("gupta", 27, "PSR J1738+0333[36] +0.06 1.46−0.05", s["J1738+0333"]["pulsar_mass_msun"], [1.46, 0.06, 0.05]),
        ("gupta", 27, "0.181+0.008 −0.007", s["J1738+0333"]["companion_mass_msun"], [0.181, 0.008, 0.007]),
        ("gupta", 27, "0.3547907398724(13)", s["J1738+0333"]["orbital_period_d"], [0.3547907398724, 13e-13]),
        ("gupta", 27, "−25.9(3.2) × 10−15", s["J1738+0333"]["pb_dot"], [-25.9e-15, 3.2e-15]),
        ("gupta", 27, "PSR J0348+0432 [6] 2.01(4)", s["J0348+0432"]["pulsar_mass_msun"], [2.01, 0.04, 0.04]),
        ("gupta", 27, "0.172(3)", s["J0348+0432"]["companion_mass_msun"], [0.172, 0.003, 0.003]),
        ("gupta", 27, "0.102424062722(7)", s["J0348+0432"]["orbital_period_d"], [0.102424062722, 7e-12]),
        ("gupta", 27, "−0.273(45) × 10−12", s["J0348+0432"]["pb_dot"], [-0.273e-12, 0.045e-12]),
        ("gupta", 27, "PSR J1012+5307 [21] [52] 1.64(0.22)", s["J1012+5307"]["pulsar_mass_msun"], [1.64, 0.22, 0.22]),
        ("gupta", 27, "0.16(0.02)", s["J1012+5307"]["companion_mass_msun"], [0.16, 0.02, 0.02]),
        ("gupta", 27, "0.60467272355(3)", s["J1012+5307"]["orbital_period_d"], [0.60467272355, 3e-11]),
        ("gupta", 27, "−1.5(1.5) × 10−14", s["J1012+5307"]["pb_dot"], [-1.5e-14, 1.5e-14]),
        ("gupta", 27, "PSR J0737-3039 [51] 1.3381(7) 1.2489(7) 0.10225256248(5) −1.252(17) × 10−12",
         s["J0737-3039"]["pulsar_mass_msun"] + s["J0737-3039"]["companion_mass_msun"] + s["J0737-3039"]["orbital_period_d"] + s["J0737-3039"]["pb_dot"],
         [1.3381, 0.0007, 0.0007, 1.2489, 0.0007, 0.0007, 0.10225256248, 5e-11, -1.252e-12, 0.017e-12]),
        ("gupta", 27, "is the observed value of", None, None),
        ("gupta", 26, "O(10−7 ) eccentricity and 8.5-hour period, 0.17 eccentricity and 4.74-hour period and O(10−7 ) eccentricity and 14.5-hour period", None, None),
        ("will", 71, "= (−25.9 ± 3.2) × 10−15 s s−1", w["J1738+0333"]["intrinsic_pb_dot"], [-25.9e-15, 3.2e-15]),
        ("will", 71, "to give a value of the intrinsic period decay", None, None),
        ("will", 71, "determined directly to be 0.181 M⊙", w["J1738+0333"]["masses_msun"]["companion"], 0.181),
        ("will", 71, "pulsar mass 1.46 M⊙", w["J1738+0333"]["masses_msun"]["pulsar"], 1.46),
        ("will", 73, "Values for orbit period derivatives include corrections for galactic kinematic effects", None, None),
        ("will", 73, "(3.4 ± 1.1) × 10−7", e["J1738+0333"], [3.4e-7, 1.1e-7]),
        ("will", 73, "−0.026(3)", w["J1738+0333"]["table_8_pb_dot_1e-12"], [-0.026, 0.003]),
        ("will", 72, "low eccentricity (2 × 10−6 ) orbit", e["J0348+0432"], 2.0e-6),
        ("will", 72, "0.172 M⊙ for the white dwarf and 2.01 ± 0.04 M⊙ for the pulsar", [w["J0348+0432"]["masses_msun"]["companion"]] + w["J0348+0432"]["masses_msun"]["pulsar"], [0.172, 2.01, 0.04]),
        ("will", 72, "agrees with the GR prediction within 20 percent", None, None),
    ]
    cache, bad = {}, 0

    def close(a, b):
        if isinstance(a, list):
            return len(a) == len(b) and all(close(x, y) for x, y in zip(a, b))
        return abs(a - b) <= 1e-9 * max(abs(a), abs(b))

    for paper, page, printed, typed, expected in checks:
        if paper not in cache:
            cache[paper] = pages(PDFS[paper])
        found = printed in cache[paper][page - 1]
        same = typed is None or close(typed, expected)
        if not (found and same):
            bad += 1
            print(f"MISMATCH {paper} p.{page}: {printed!r} found={found} typed={typed!r} expected={expected!r}")
    print(f"{len(checks) - bad} of {len(checks)} entries found as printed on the stated page with the typed value")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
