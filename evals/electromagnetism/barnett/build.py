"""Five cases: the gyromagnetic ratio of five magnetic materials from magnetization by rotation.

Barnett 1915 (steel): the target is computed from the printed deflection per unit speed and the
printed calibration, H/n = (1/2)(0.050 mm/r.p.s.)(1.26e-5 gauss/mm), as g' = 4 pi (m/e) / |H/n| with
the electron's charge-to-mass quotient from CODATA (electromagnetic units: 1e-4 of the SI value in
C/kg).  The paper's own comparison, with e/m = 1.77e7, is in the meta.
Gd, Tb, Dy and FeCo nanogranules: g' and its error as the review arXiv:2211.02241 prints them.
"""
import math

ELEMENT_OF = {"steel": "Fe", "Gd": "Gd", "Tb": "Tb", "Dy": "Dy", "FeCo nanogranules in MgF2": "Fe"}
EMU_PER_GRAM_PER_SI = 1.0e-4          # (C/kg) -> (abcoulomb/g): 1 abC = 10 C, 1 kg = 1000 g
PROBE_ELEMENTS = ("Pr", "Nd", "Ho", "Er", "Ni")


def build(ctx):
    shared = ctx.pack_module()
    numbers = shared.atomic_numbers(ctx)
    barnett = shared.load(ctx, "barnett_1915")
    review = shared.load(ctx, "gyromagnetic_2022")
    charge_to_mass_emu = abs(shared.codata(ctx)["electron charge to mass quotient"][0]) * EMU_PER_GRAM_PER_SI

    def case(identifier, material, state, g, sigma, meta):
        return {"id": identifier,
                "inputs": {"material": material, "magnetic_element_atomic_number": numbers[ELEMENT_OF[material]], "state": state},
                "targets": {"gyromagnetic_g_factor": g}, "sigma": {"gyromagnetic_g_factor": sigma}, "meta": meta}

    deflection = barnett["deflection_per_speed_mm_per_rps"]["value"]
    calibration = barnett["intensity_per_deflection_gauss_per_mm"]
    field_per_rps = 0.5 * deflection * calibration["value"] * 10.0 ** calibration["exponent"]
    g_steel = 4.0 * math.pi / (charge_to_mass_emu * field_per_rps)
    relative = barnett["single_set_scatter_percent"]["value"] / 100.0
    classical = barnett["classical_maximum_gauss_per_rps"]
    printed = barnett["intensity_per_speed_gauss_per_rps"]
    cases = [case("barnett-1915-steel", "steel", "ferromagnetic rod, magnetized by rotation", g_steel, relative * g_steel,
                  {"field_per_rps_gauss": field_per_rps, "ratio_of_printed_values": classical["value"] / printed["value"],
                   "other_line_g": g_steel * deflection / barnett["deflection_per_speed_other_line"]["value"],
                   "source": "Phys. Rev. 6, 239 (1915)"})]
    for row in review["rare_earths"]["values"]:
        cases.append(case(f"{row['material'].lower()}-paramagnet", row["material"], review["rare_earths"]["state"],
                          row["g"], row["sigma"], {"source": "arXiv:2211.02241, its ref. 281"}))
    row = review["feco_nanogranules"]["value"]
    cases.append(case("feco-nanogranules", row["material"], review["feco_nanogranules"]["state"], row["g"], row["sigma"],
                      {"source": "arXiv:2211.02241, its ref. 282", "bulk_feco_no_error": review["feco_bulk"]["value"]["g"]}))
    probes = [{"inputs": {"material": element, "magnetic_element_atomic_number": numbers[element],
                          "state": "paramagnetic metal" if element != "Ni" else "ferromagnetic metal"},
               "n": {"gyromagnetic_g_factor": 1}} for element in PROBE_ELEMENTS]
    return {"cases": cases, "probe_inputs": probes}
