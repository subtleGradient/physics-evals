"""Two cases: the Verdet constant of a flint glass (SF57) and of fused silica against wavelength.

Inputs: the wavelengths, and the measured dispersion of the glass as its Sellmeier formula,
n^2 = 1 + sum_i B_i lambda^2 / (lambda^2 - lambda_i^2), read from the refractiveindex.info files
(Schott's catalogue formula for SF57, Malitson's for fused silica).  The two files use two
conventions for the resonance (a squared wavelength in micrometres squared for 'formula 2', a
wavelength in micrometres for 'formula 1'); both are turned into resonance wavelengths in metres.
Targets: the measured Verdet constants in rad/(T m) with the papers' errors (statistical and
systematic in quadrature for SF57).
"""
import math

import yaml

MICRON = 1.0e-6
NANOMETRE = 1.0e-9


def sellmeier(ctx, relative):
    """(strengths B_i, resonance wavelengths in m) of the first formula block of a database file."""
    document = yaml.safe_load(ctx.data(f"classic-experiments/{relative}").read_text(encoding="utf-8"))
    block = next(entry for entry in document["DATA"] if entry["type"].startswith("formula"))
    numbers = [float(token) for token in block["coefficients"].split()]
    assert numbers[0] == 0.0, "constant term expected to be zero"
    strengths, resonances = numbers[1::2], numbers[2::2]
    if block["type"] == "formula 2":            # resonance given as a squared wavelength
        resonances = [math.sqrt(value) for value in resonances]
    else:
        assert block["type"] == "formula 1"     # resonance given as a wavelength
    return strengths, [value * MICRON for value in resonances], document


def index(strengths, resonances, wavelength):
    return math.sqrt(1.0 + sum(b * wavelength ** 2 / (wavelength ** 2 - r ** 2) for b, r in zip(strengths, resonances)))


def build(ctx):
    data = ctx.pack_module().load(ctx, "verdet_constants")
    cases = []
    for key, label in (("sf57", "SF57 flint glass"), ("fused_silica", "fused silica")):
        entry = data[key]
        strengths, resonances, document = sellmeier(ctx, entry["glass_file"])
        rows = entry["rows"]
        wavelengths = [row["wavelength_nm"] * NANOMETRE for row in rows]
        if key == "sf57":
            scale = entry["unit"]["scale_to_rad_per_tesla_metre"]
            values = [row["verdet"] * scale for row in rows]
            sigmas = [math.hypot(row["stat"], row["syst"]) * scale for row in rows]
        else:
            values = [math.radians(row["verdet"]) for row in rows]
            sigmas = [math.radians(row["sigma"]) for row in rows]
        meta = {"refractive_index_at_each_wavelength": [round(index(strengths, resonances, w), 5) for w in wavelengths]}
        catalogue = (document.get("PROPERTIES") or {}).get("nd")
        if catalogue:
            meta["catalogue_nd"] = catalogue
        cases.append({
            "id": key.replace("_", "-"),
            "inputs": {"material": label, "wavelength_m": wavelengths,
                       "sellmeier_strengths": strengths, "sellmeier_resonance_wavelengths_m": resonances},
            "targets": {"verdet_rad_per_t_m": values},
            "sigma": {"verdet_rad_per_t_m": sigmas},
            "meta": meta,
        })
    return {"cases": cases}
