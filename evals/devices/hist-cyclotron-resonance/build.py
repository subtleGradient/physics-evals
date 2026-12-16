"""The two resonances reported in Lawrence's cyclotron patent (U.S. 1,948,384): protons and H2+ ions.

A case is one ion.  Inputs: the magnetic field at which ions reached the collector, and the
charge-to-mass ratio of the ion as the patent lists it (Birge 1929).  Target: the wave length of the
oscillator, 37.5 m.  The errors are those of print (README): the wave length is printed to half a metre,
the fields to 50 and 100 gauss; a uniform rounding error of those steps.
"""
import math

import yaml

NAMES = ("magnetic_field_gauss", "charge_to_mass_esu_per_g")
# Questions with no measured answer.  Round numbers, not data.
OFF_GRID = [(10000.0, 1.0e14), (3000.0, 3.0e14), (15000.0, 5.0e17)]


def rounding_sigma(step):
    return step / math.sqrt(12.0)


def build(ctx):
    spec = yaml.safe_load(ctx.data("hist-lawrence-cyclotron-patent/numbers.yaml").read_text(encoding="utf-8"))
    typed = {entry["id"]: entry["value"] for entry in spec["numbers"]}
    wavelength = typed["wavelength_m"]
    wavelength_relative = rounding_sigma(0.5) / wavelength
    cases = []
    for name, field_key, ratio_key, field_step in (("protons", "field_protons_gauss", "e_over_m_proton_esu_per_g", 50.0),
                                                   ("hydrogen-molecule-ions", "field_h2_ions_gauss", "e_over_m_h2_ion_esu_per_g", 100.0)):
        field = float(typed[field_key])
        field_relative = rounding_sigma(field_step) / field
        relative = math.hypot(wavelength_relative, field_relative)
        cases.append({
            "id": name,
            "inputs": dict(zip(NAMES, (field, float(typed[ratio_key])))),
            "targets": {"resonant_wavelength_m": wavelength},
            "sigma": {"resonant_wavelength_m": relative * wavelength},
            "meta": {"relative_sigma_terms": {"wavelength_rounding": wavelength_relative, "field_rounding": field_relative},
                     "resonance_half_width_per_cent": typed["resonance_half_width_per_cent"]},
        })
    probes = [{"inputs": dict(zip(NAMES, values)), "n": {"resonant_wavelength_m": 1}} for values in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
