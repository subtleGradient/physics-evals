"""The Lamb shift of muonic hydrogen, asked from the proton radius that electronic spectroscopy gives.

One case.  Target: the CREMA measurement as printed in CODATA 2022, Table XIV.  Input radius: CODATA 2022,
Table XVI, the adjustment without muonic-atom data.  The uncertainty of the input radius is carried into the
error with the slope dE/dr = 2 C r of the finite-size term (C from Table XV); see eval.yaml, theory_laden.
"""
import math

import yaml

DATA = "muonic-atoms-typed/lamb_shifts_and_radii.yaml"


NUCLEI = {   # name -> (charge number, name of the mass in the CODATA table, key of the measured Lamb shift)
    "proton": (1, "proton mass in u", "muonic_hydrogen"),
    "deuteron": (1, "deuteron mass in u", "muonic_deuterium"),
    "helion": (2, "helion mass in u", "muonic_helium3"),
}


def radius_error(entry):
    """Printed total error, or the quadrature sum of the printed components."""
    if "error_fm" in entry:
        return entry["error_fm"]
    return math.sqrt(sum(component ** 2 for component in entry["error_components_fm"]))


def case(case_id, typed, shared_constants, nucleus, radius_key):
    charge, mass_name, shift_key = NUCLEI[nucleus]
    shift = typed["lamb_shifts"][shift_key]
    radius = typed["electron_side_radii"][radius_key]
    slope = 2.0 * typed["theory_coefficients"][nucleus]["c_milli_ev_per_fm2"] * radius["value_fm"]   # meV per fm
    sigma_r = radius_error(radius)
    sigma_input = abs(slope) * sigma_r
    return {
        "id": case_id,
        "inputs": {
            "nuclear_charge": charge,
            "nuclear_mass_u": shared_constants[mass_name][0],
            "nuclear_charge_radius_fm": radius["value_fm"],
            "lepton_mass_u": shared_constants["muon mass in u"][0],
        },
        "targets": {"lamb_shift_milli_ev": shift["value_milli_ev"]},
        "sigma": {"lamb_shift_milli_ev": math.hypot(shift["error_milli_ev"], sigma_input)},
        "meta": {
            "radius_source": radius_key, "radius_year": radius["year"], "radius_sigma_fm": sigma_r,
            "radius_file": radius["file"], "radius_page": radius["page"],
            "sigma_measured_milli_ev": shift["error_milli_ev"], "sigma_from_input_radius_milli_ev": sigma_input,
            "slope_milli_ev_per_fm": slope, "target_page": shift["page"], "target_where": shift["where"],
        },
    }


def build(ctx):
    typed = yaml.safe_load(ctx.data(DATA).read_text(encoding="utf-8"))
    constants = ctx.pack_module().codata(ctx)
    counted = case("muH-from-electronic-spectroscopy-2022", typed, constants, "proton", "proton_codata2022_electronic_spectroscopy")
    probes = []
    for nucleus, radius in (("deuteron", 2.1326), ("proton", 0.5), ("proton", 1.2)):   # asked, not scored; 2.1326 is the typed r_d
        inputs = dict(counted["inputs"], nuclear_mass_u=constants[f"{nucleus} mass in u"][0], nuclear_charge_radius_fm=radius)
        probes.append({"inputs": inputs})
    return {"cases": [counted], "probe_inputs": probes}
