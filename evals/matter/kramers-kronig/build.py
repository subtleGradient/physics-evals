"""One case per material and source: the refractive index between four anchor wavelengths, asked
of a theory that is told the measured extinction coefficient over the whole measured band.

Eleven metals of Johnson and Christy (1972, 1974) and eight semiconductors of Aspnes and Studna
(1983) and Aspnes et al. (1986), read from the refractiveindex.info database (vendored, CC0).

Everything that shapes the question is in DESIGN and ERROR_MODEL below.  Both were written, and
committed, before any theory had been run on this eval (README, "Error model").
"""
import math

DESIGN = {
    # Positions of the four anchors in the list of measured points sorted by photon energy, as
    # fractions of (number of points - 1).  The outer two bound the scored band: the tenth of the
    # points at each end of the measured band are inputs (their k is given) and never targets,
    # because the index there depends most on absorption just outside the band, which nobody gave.
    "anchor_fractions": (0.10, 0.10 + 0.80 / 3.0, 0.10 + 1.60 / 3.0, 0.90),
}

ERROR_MODEL = {
    # Uncorrelated, per target: this fraction of the modulus |n + ik| at that wavelength.
    "modulus_fraction": 0.02,
    # plus the rounding of the printed n (one unit of its last digit over sqrt(12)), in quadrature.
}

JOHNSON_CHRISTY = ["Ag", "Au", "Cu", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Pd"]
ASPNES_STUDNA = ["Si", "Ge", "GaP", "GaAs", "GaSb", "InP", "InAs", "InSb"]
SOURCES = ([(metal, f"main/{metal}/nk/Johnson.yml", "reflection and transmission of evaporated films") for metal in JOHNSON_CHRISTY]
           + [(crystal, f"main/{crystal}/nk/Aspnes.yml", "spectroscopic ellipsometry of a bulk crystal") for crystal in ASPNES_STUDNA])


def anchor_indices(count):
    return [int(math.floor(fraction * (count - 1) + 0.5)) for fraction in DESIGN["anchor_fractions"]]


def synthetic_band(centre_um, width_um, strength, count=40, lo_um=0.25, hi_um=1.6):
    """A made-up absorption band (a bell in k against wavelength), for the off-grid probe."""
    wavelengths = [hi_um * (lo_um / hi_um) ** (i / (count - 1)) for i in range(count)]
    k = [strength * math.exp(-0.5 * ((w - centre_um) / width_um) ** 2) + 0.01 for w in wavelengths]
    return wavelengths, k


def build(ctx):
    optical = ctx.pack_module("_optical")
    cases = []
    for material, relative, method in SOURCES:
        rows, reference, comments = optical.read_nk(ctx, relative)
        wavelength = [float(row[0]) for row in rows]
        n = [float(row[1]) for row in rows]
        k = [float(row[2]) for row in rows]
        anchors = anchor_indices(len(rows))
        targets = [i for i in range(anchors[0] + 1, anchors[-1]) if i not in anchors]
        sigma = [math.hypot(ERROR_MODEL["modulus_fraction"] * math.hypot(n[i], k[i]), optical.rounding_sigma(rows[i][1]))
                 for i in targets]
        cases.append({
            "id": material,
            "inputs": {"material": material,
                       "wavelength_um": wavelength,
                       "extinction_coefficient": k,
                       "anchor_wavelength_um": [wavelength[i] for i in anchors],
                       "anchor_refractive_index": [n[i] for i in anchors],
                       "target_wavelength_um": [wavelength[i] for i in targets]},
            "targets": {"refractive_index": [n[i] for i in targets]},
            "sigma": {"refractive_index": sigma},
            "meta": {"file": relative, "method": method, "points": len(rows), "targets": len(targets),
                     "band_um": [wavelength[-1], wavelength[0]], "comments": comments},
        })
    probes = []
    for name, centre, width, strength, level in (("a made-up absorber", 0.6, 0.05, 0.8, 1.5),
                                                 ("another", 0.9, 0.12, 2.5, 2.2)):
        wavelengths, k = synthetic_band(centre, width, strength)
        anchors = anchor_indices(len(wavelengths))
        targets = [i for i in range(anchors[0] + 1, anchors[-1]) if i not in anchors]
        probes.append({"inputs": {"material": name, "wavelength_um": wavelengths, "extinction_coefficient": k,
                                  "anchor_wavelength_um": [wavelengths[i] for i in anchors],
                                  "anchor_refractive_index": [level, level, level, level],
                                  "target_wavelength_um": [wavelengths[i] for i in targets]},
                       "n": {"refractive_index": len(targets)}})
    return {"cases": cases, "probe_inputs": probes}
