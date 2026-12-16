"""One case: the spacing of the maxima of the collector current in mercury vapour (Franck and Hertz 1914).

Target and sigma are the two numbers the paper prints: the adopted spacing, 4.9 V, and the accuracy the
authors claim for the method, a tenth of a volt (all their spacings lie between 4.8 and 5.0 V).  Fixed
before any theory was run (see eval.yaml).

Inputs are two spectroscopic facts about mercury, read from the NIST tables: the wavelength of the
resonance line 6s2 1S0 - 6s6p 3P1 in air, and the energy of the series limit (the ionization energy).
"""
import csv

import yaml


def _cell(text):
    text = text.strip()
    return text[2:-1].strip() if text.startswith('="') else text


def _rows(path):
    with open(path, newline="") as handle:
        reader = csv.reader(handle)
        header = [name.strip() for name in next(reader)]
        for raw in reader:
            yield dict(zip(header, (_cell(cell) for cell in raw)))


def resonance_line(ctx):
    """The row of the Hg I line table for 6s2 1S0 - 6s6p 3P1."""
    found = [row for row in _rows(ctx.data("nist-asd-spectra/lines/Hg_I_lines_50-2000nm_Aki.csv"))
             if row["conf_i"] == "5d10.6s2" and row["conf_k"] == "5d10.6s.6p" and row["term_k"] == "3P*" and row["J_k"] == "1"]
    if len(found) != 1:
        raise ValueError(f"expected one resonance line, found {len(found)}")
    return found[0]


def ionization_limit(ctx):
    """The first limit of the Hg I level table: Hg II 6s 2S1/2."""
    for row in _rows(ctx.data("nist-asd-spectra/levels/Hg_I_levels_eV_lande-g.csv")):
        if row["Term"] == "Limit":
            return row
    raise ValueError("no limit row")


def build(ctx):
    paper = yaml.safe_load(ctx.data("franck-hertz-1914/franck_hertz_1914.yaml").read_text(encoding="utf-8"))
    spacing = paper["maxima_spacing_volt"]
    line, limit = resonance_line(ctx), ionization_limit(ctx)
    case = {
        "id": "mercury-vapour",
        "inputs": {"resonance_line_air_wavelength_nm": float(line["obs_wl_vac(nm)"]),
                   "ionization_energy_ev": float(limit["Level (eV)"])},
        "targets": {"maxima_spacing_volt": float(spacing["value"])},
        "sigma": {"maxima_spacing_volt": float(spacing["accuracy_volt"])},
        "meta": {"range_volt": spacing["range"], "authors_h_nu_in_volt": paper["not_scored"]["authors_h_nu_in_volt"],
                 "upper_level_ev": float(line["Ek(eV)"]), "line_unc_nm": float(line["unc_obs_wl"])},
    }
    return {"cases": [case]}
