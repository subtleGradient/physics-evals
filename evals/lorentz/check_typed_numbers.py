#!/usr/bin/env python3
"""Machine check of the numbers typed into data/lorentz-tests/*.yaml against the PDFs.

    python3 evals/lorentz/check_typed_numbers.py        (needs pdftotext and the uploads root)

For every typed table the script rebuilds, from the YAML values, the line as the paper prints it
and looks for it in the text extracted from the PDF.  It is not a substitute for a second reader
(the same context wrote the YAML and the patterns), but it catches a mistyped digit: a wrong
value produces a line that is not in the paper.
"""
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from harness import paths  # noqa: E402

DATA = ROOT / "data" / "lorentz-tests"
PDFS = {
    "herrmann2009": "35_reference-pdfs-3/1002.1284_Herrmann-rotating-optical-cavity-Lorentz.pdf",
    "nagel2015": "38_reference-pdfs-4-invalidation-suite/1412.6954_Nagel-Lorentz-symmetry-electrodynamics-1e-18.pdf",
    "botermann2014": "35_reference-pdfs-3/1409.7951_Botermann-Ives-Stilwell-time-dilation.pdf",
    "pruttivarasin2015": "38_reference-pdfs-4-invalidation-suite/1412.2194_Pruttivarasin-Michelson-Morley-electrons.pdf",
    "sanner2019": "38_reference-pdfs-4-invalidation-suite/1809.10742_Sanner-optical-clock-Lorentz-symmetry.pdf",
    "vasileiou2013": "38_reference-pdfs-4-invalidation-suite/1305.3463_Vasileiou-Fermi-LAT-LIV-constraints.pdf",
    "schlamminger2008": "38_reference-pdfs-4-invalidation-suite/0712.0607_Schlamminger-rotating-torsion-balance-EP.pdf",
    "touboul2022": "38_reference-pdfs-4-invalidation-suite/2209.15487_Touboul-MICROSCOPE-final-results.pdf",
}


def text_of(key):
    pdf = paths.uploads_root() / PDFS[key]
    raw = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    raw = raw.replace("\u2212", "-").replace("\u00d7", "x").replace("\u00b1", "+-").replace("\u223c", "~")
    return re.sub(r"\s+", " ", raw)


def squeeze(text):
    return re.sub(r"\s+", "", text)


def number(value):
    """A number as a paper prints it: no trailing '.0' for integers, otherwise as typed."""
    text = repr(float(value))
    return text[:-2] if text.endswith(".0") else text


def mantissa(value, exponent, digits=1):
    return f"{value / 10.0 ** exponent:.{digits}f}"


failures = []
checked = 0


def expect(key, snippet, text, loose=True):
    """snippet must occur in the extracted text; loose ignores all white space."""
    global checked
    checked += 1
    found = squeeze(snippet) in squeeze(text) if loose else snippet in text
    if not found:
        failures.append((key, snippet))
        print(f"FAIL {key}: not found: {snippet!r}")


def load(name):
    return yaml.safe_load((DATA / f"{name}.yaml").read_text(encoding="utf-8"))


# ---- 1002.1284
data, text = load("herrmann2009"), text_of("herrmann2009")
comma = {"Cc1": "-9, 9", "Sc1": "-2, 7"}                 # printed with decimal commas
for name, entry in data["modulation_amplitudes_1e-18"].items():
    if name == "where":
        continue
    value, sigma = entry
    expect("herrmann2009", f"{name} = {comma.get(name, f'{value:.1f}')} +- {sigma:.1f}", text)
for name, entry in data["sme_kappa_e_minus_1e-17"].items():
    if name != "where":
        expect("herrmann2009", f"{entry[0]:.2f} +- {entry[1]:.2f}", text)
fit = data["rms_fit"]
expect("herrmann2009", f"= ({fit['value'] * 1e12:.0f} +- {fit['sigma'] * 1e12:.0f}) x 10-12", text)
expect("herrmann2009", f"vc = {fit['sun_speed_cmb_kms']:.0f} km/s", text)
expect("herrmann2009", f"psi = {fit['apex_right_ascension_deg']:.0f}".replace("psi", "\u03c8"), text)
expect("herrmann2009", f"v\u2295 = {fit['earth_orbital_speed_kms']:.0f} km/s", text)
expect("herrmann2009", f"\u03c7 = {data['experiment']['colatitude_deg']}", text)

# ---- 1412.6954
data, text = load("nagel2015"), text_of("nagel2015")
for table in ("kappa_e_minus_1e-18", "kappa_o_plus_1e-14"):
    for name, entry in data[table].items():
        if name != "where":
            value, sigma = entry
            shown = f"{value:.0f} ({sigma:.0f})" if abs(value) > 100 else f"{value:.1f} ({sigma:.1f})"
            expect("nagel2015", shown, text)
expect("nagel2015", f"{data['kappa_tr_1e-10']['value']:.1f} ({data['kappa_tr_1e-10']['sigma']:.1f})", text)
expect("nagel2015", f"latitude {data['experiment']['latitude_deg']}", text)
expect("nagel2015", "(9.9E-5)", text)

# ---- 1409.7951
data, text = load("botermann2014"), text_of("botermann2014")
for key, entry in data["frequencies_mhz"].items():
    if key == "where":
        continue
    whole, _, fraction = repr(entry["value"]).partition(".")
    grouped = " ".join([whole[max(0, i - 3):i] for i in range(len(whole), 0, -3)][::-1])
    expect("botermann2014", f"{grouped}.{fraction}", text)
expect("botermann2014", "(1.5 +- 2.3) x 10-9", text)
for group in data["budget_mhz"].values():
    for value in group.values():
        expect("botermann2014", number(value), text)

# ---- 1412.2194 and 1809.10742: rows of uncorrelated combinations
labels = ("cX-Y", "cXY", "cXZ", "cYZ")
data, text = load("pruttivarasin2015"), text_of("pruttivarasin2015")
for row in data["combinations"]["rows"]:
    exponent = int(f"{row['sigma']:e}".split("e")[1])
    parts = [f"{coefficient:+.2f}{label}" for coefficient, label in zip(row["coefficients"], labels)]
    parts[0] = parts[0].lstrip("+")
    expect("pruttivarasin2015", " ".join(parts) + f" {mantissa(row['value'], exponent)} +- {mantissa(row['sigma'], exponent)} x 10-{-exponent}", text)
expect("pruttivarasin2015", "52.1", text)
expect("pruttivarasin2015", "3:00 AM Coordinated Universal Time (UTC) on 19th April, 2014", text)
data, text = load("sanner2019"), text_of("sanner2019")
for row in data["combinations"]["rows"]:
    exponent = int(f"{row['sigma']:e}".split("e")[1])
    parts = [f"{abs(coefficient):.2f}{label}" for coefficient, label in zip(row["coefficients"], labels)]
    signs = ["-" if (coefficient < 0 or (coefficient == 0 and str(coefficient).startswith("-"))) else "+" for coefficient in row["coefficients"]]
    line = ("-" if signs[0] == "-" else "") + parts[0] + "".join(f" {sign} {part}" for sign, part in zip(signs[1:], parts[1:]))
    expect("sanner2019", line, text)
    expect("sanner2019", f"{mantissa(row['value'], exponent)} +- {mantissa(row['sigma'], exponent)} x 10-{-exponent}", text)
expect("sanner2019", "\u03c7 = 37.7", text)

# ---- 1305.3463
data, text = load("vasileiou2013"), text_of("vasileiou2013")
for name, burst in data["bursts"].items():
    short = name[3:]
    expect("vasileiou2013", f"{short} {number(burst['redshift'])}", text)
    expect("vasileiou2013", f"{burst['kappa_1']:.2f} {burst['kappa_2']:.2f}", text)
    limits = data["limits_with_intrinsic_effects"][name]
    expect("vasileiou2013", f"{short} " + " ".join(repr(float(limits[key])) for key in ("n1_subluminal", "n1_superluminal", "n2_subluminal", "n2_superluminal")), text)
for order in ("n1", "n2"):
    for name, methods in data["total_dispersion_99cl"][order].items():
        # the rows printed "(x10^3)" in the paper are stored divided by 1000
        for factor in (1.0, 1000.0):
            values = [value * factor for key in ("pv", "smm", "ml") for value in methods[key]]
            line = " ".join(number(round(value, 6)) for value in values)
            if squeeze(line) in squeeze(text):
                break
        expect("vasileiou2013", line, text)
cosmology = data["cosmology"]
expect("vasileiou2013", f"M = {cosmology['omega_m']} and", text)
expect("vasileiou2013", f"{cosmology['omega_lambda']} [38]", text)
expect("vasileiou2013", f"H0 = {cosmology['hubble_constant_km_s_mpc']} +- {cosmology['hubble_constant_sigma']}", text)

# ---- 0712.0607 and 2209.15487
data = load("free_fall")["experiments"]
text = text_of("schlamminger2008")
entry = data["eotwash2008"]
expect("schlamminger2008", f"({entry['eotvos'] * 1e13:.1f}+-{entry['sigma'] * 1e13:.1f})x10-13", text)
expect("schlamminger2008", "(0.6+-3.1)x10-15", text)
for value in entry["baryons_per_u"].values():
    expect("schlamminger2008", repr(value), text)
entry = data["eotwash2008-galaxy"]
expect("schlamminger2008", f"= ({entry['eotvos_dark_matter'] * 1e5:.0f} +- {entry['sigma_dark_matter'] * 1e5:.0f}) x 10-5", text)
expect("schlamminger2008", f"({entry['differential_acceleration_m_s2'][0] * 1e15:.1f} +- {entry['differential_acceleration_m_s2'][1] * 1e15:.1f}) x 10-15 m/s2", text)
expect("schlamminger2008", "only about a quarter of the total acceleration", text)
text = text_of("touboul2022")
entry = data["microscope2022"]
expect("touboul2022", f"[{entry['eotvos'] * 1e15:.1f} +- {entry['sigma_stat'] * 1e15:.1f} (stat) +- {entry['sigma_syst'] * 1e15:.1f} (syst)] x 10-15", text)
reference = entry["reference_pair"]
expect("touboul2022", f"[{reference['eotvos'] * 1e15:.1f} +- {reference['sigma_stat'] * 1e15:.1f} (stat) +- {reference['sigma_syst'] * 1e15:.1f} (syst)] x 10-15", text)
expect("touboul2022", "PtRh(90/10) and TiAlV(90/6/4)", text)

print(f"{checked - len(failures)} of {checked} typed entries found in the PDFs as printed")
sys.exit(1 if failures else 0)
