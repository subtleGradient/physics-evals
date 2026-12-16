"""The deuteron's rms charge radius by electron-based method, given the radius from muonic deuterium.

Three cases: electron-deuteron scattering, deuterium spectroscopy alone, and the H-D isotope shift combined
with the muonic proton radius, r_d = sqrt(r_p(muonic)^2 + [r_d^2 - r_p^2](isotope shift)).
"""
import math


def build(ctx):
    shared = ctx.pack_module("_muonic")
    typed = shared.typed(ctx)
    muonic = typed["rd_muonic_2022"]
    given = {"nuclear_charge": 1, "mass_number": 2, "radius_from_muonic_atom_fm": float(muonic["value"])}
    cases = []
    for case_id, method, key in [("scattering", "electron-scattering", "rd_ed_scattering"),
                                 ("spectroscopy-2022", "deuterium-spectroscopy", "rd_electronic_2022_no_isotope_shift")]:
        measured = typed[key]
        sigma = shared.total_sigma(measured)
        cases.append({
            "id": case_id, "inputs": dict(given, method=method),
            "targets": {"charge_radius_fm": float(measured["value"])},
            "sigma": {"charge_radius_fm": math.hypot(sigma, float(muonic["sigma"]))},
            "meta": {"published_sigma_fm": sigma, "muonic_sigma_fm": float(muonic["sigma"]), "source": measured["where"]},
        })
    proton, shift = typed["rp_muonic_2022"], typed["isotope_shift_rd2_minus_rp2"]
    radius = math.sqrt(float(proton["value"]) ** 2 + float(shift["value"]))
    sigma = math.hypot(2.0 * float(proton["value"]) * float(proton["sigma"]), float(shift["sigma"])) / (2.0 * radius)
    cases.append({
        "id": "isotope-shift", "inputs": dict(given, method="isotope-shift-with-muonic-proton"),
        "targets": {"charge_radius_fm": radius},
        "sigma": {"charge_radius_fm": math.hypot(sigma, float(muonic["sigma"]))},
        "meta": {"published_sigma_fm": sigma, "muonic_sigma_fm": float(muonic["sigma"]),
                 "source": "built from " + proton["where"] + " and " + shift["where"]},
    })
    return {"cases": cases}
