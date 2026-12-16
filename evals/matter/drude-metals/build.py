"""Three cases per metal: n and k in the mid infrared, the near infrared and at the red end of the
visible, asked of a theory that is given n and k measured in the far infrared.

Ten metals from the infrared compilations of Ordal et al. (1985, 1987, 1988), read from the
refractiveindex.info database (vendored, CC0).  DESIGN and ERROR_MODEL were written before any
theory was run on this eval.
"""
import math

DESIGN = {
    "given_from_um": 20.0,                                   # points at or beyond this wavelength are inputs
    "bands": (("mid-infrared", 5.0, 20.0),                   # targets, by wavelength in micrometres: [lo, hi)
              ("near-infrared", 1.5, 5.0),
              ("red-edge", 0.0, 1.5)),
}

ERROR_MODEL = {
    # Uncorrelated, per target and for n and k alike: this fraction of the modulus |n + ik|.
    "modulus_fraction": 0.05,
}

METALS = ["Al", "Au", "Cu", "Fe", "Mo", "Ni", "Pb", "Ta", "Ti", "W"]

# A made-up metal for the off-grid probe: (wavelength um, n, k) in the far infrared.
OFF_GRID = [("a metal that was not measured", [(100.0, 150.0, 210.0), (50.0, 80.0, 130.0), (25.0, 40.0, 85.0)], [10.0, 3.0, 1.0])]


def build(ctx):
    optical = ctx.pack_module("_optical")
    cases = []
    for metal in METALS:
        relative = f"main/{metal}/nk/Ordal.yml"
        rows, reference, comments = optical.read_nk(ctx, relative)
        table = [(float(w), float(n), float(k)) for w, n, k in rows]
        given = [row for row in table if row[0] >= DESIGN["given_from_um"]]
        for band, lo, hi in DESIGN["bands"]:
            targets = [row for row in table if lo <= row[0] < hi]
            sigma = [ERROR_MODEL["modulus_fraction"] * math.hypot(n, k) for _, n, k in targets]
            cases.append({
                "id": f"{metal}-{band}",
                "inputs": {"material": metal,
                           "given_wavelength_um": [row[0] for row in given],
                           "given_refractive_index": [row[1] for row in given],
                           "given_extinction_coefficient": [row[2] for row in given],
                           "target_wavelength_um": [row[0] for row in targets]},
                "targets": {"refractive_index": [row[1] for row in targets],
                            "extinction_coefficient": [row[2] for row in targets]},
                "sigma": {"refractive_index": sigma, "extinction_coefficient": sigma},
                "meta": {"file": relative, "band": band, "given_points": len(given), "targets": len(targets)},
            })
    probes = [{"inputs": {"material": name,
                          "given_wavelength_um": [row[0] for row in given],
                          "given_refractive_index": [row[1] for row in given],
                          "given_extinction_coefficient": [row[2] for row in given],
                          "target_wavelength_um": targets},
               "n": {"refractive_index": len(targets), "extinction_coefficient": len(targets)}}
              for name, given, targets in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
