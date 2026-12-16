"""The proton's rms charge radius by electron-based method, given the radius from muonic hydrogen.

Three cases, one per independent electron-based determination.  The two scattering experiments are told apart
by the range of momentum transfer they covered, which is part of the question: the radius is the slope of the
form factor at zero momentum transfer, and the experiments extrapolate to it from different distances.
Older spectroscopic values (0.8764(89) fm from hydrogen lines up to 2011; the CODATA-2010 value 0.8775(51) fm)
are in the README: their data are contained in the 2022 adjustment, so they are not separate cases.
"""
import math

CASES = [
    ("scattering-mainz2010", "electron-scattering", "rp_mainz_2010", "q2_range_mainz_2010"),
    ("scattering-prad2019", "electron-scattering", "rp_prad_2019", "q2_range_prad_2019"),
    ("spectroscopy-2022", "hydrogen-spectroscopy", "rp_electronic_2022", None),
]


def build(ctx):
    shared = ctx.pack_module("_muonic")
    typed = shared.typed(ctx)
    muonic = typed["rp_muonic_2022"]
    cases = []
    for case_id, method, key, q2_key in CASES:
        measured = typed[key]
        sigma = shared.total_sigma(measured)
        inputs = {"nuclear_charge": 1, "mass_number": 1, "radius_from_muonic_atom_fm": float(muonic["value"]), "method": method}
        if q2_key:
            inputs["q2_min_gev2"] = float(typed[q2_key]["q2_min_gev2"])
            inputs["q2_max_gev2"] = float(typed[q2_key]["q2_max_gev2"])
        cases.append({
            "id": case_id,
            "inputs": inputs,
            "targets": {"charge_radius_fm": float(measured["value"])},
            "sigma": {"charge_radius_fm": math.hypot(sigma, float(muonic["sigma"]))},
            "meta": {"published_sigma_fm": sigma, "muonic_sigma_fm": float(muonic["sigma"]), "source": measured["where"]},
        })
    return {"cases": cases}
