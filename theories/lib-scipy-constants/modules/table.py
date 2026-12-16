"""Adapter: questions whose answer is an entry of scipy.constants (the CODATA recommended values SciPy ships).

A lookup and nothing else: no entry is combined with another, and no formula is applied to one.  Where a
question needs more than one entry of the table, the row abstains.
"""
import numpy as np
from pe_theory import Abstain, observable
from scipy import constants as table


def _entry(name):
    return float(table.physical_constants[name][0])


@observable("constants.alpha")
def alpha(inputs, ctx):
    return {"alpha": _entry("fine-structure constant")}


@observable("constants.proton_electron_mass_ratio")
def proton_electron_mass_ratio(inputs, ctx):
    return {"ratio": _entry("proton-electron mass ratio")}


@observable("lepton.anomalous_magnetic_moment")
def anomalous_magnetic_moment(inputs, ctx):
    names = {"e": "electron mag. mom. anomaly", "mu": "muon mag. mom. anomaly"}
    if inputs.get("lepton") not in names:
        raise Abstain("the table has the anomaly of the electron and of the muon only")
    return {"anomaly": _entry(names[inputs["lepton"]])}


@observable("particle.mass")
def particle_mass(inputs, ctx):
    names = {"tau": "tau mass energy equivalent in MeV", "e": "electron mass energy equivalent in MeV",
             "mu": "muon mass energy equivalent in MeV", "p": "proton mass energy equivalent in MeV",
             "n": "neutron mass energy equivalent in MeV"}
    if inputs.get("particle") not in names:
        raise Abstain(f"the CODATA table has no mass for {inputs.get('particle')!r} (leptons and nucleons only; no W, Z, Higgs or quark)")
    return {"mass_gev": _entry(names[inputs["particle"]]) / 1000.0}


@observable("hall.quantized_resistance")
def quantized_resistance(inputs, ctx):
    if float(inputs["plateau_index"]) != 1.0:
        raise Abstain("the table has the von Klitzing constant, the resistance of the first plateau; it states no law for the others")
    return {"hall_resistance_ohm": _entry("von Klitzing constant")}


@observable("gravity.constant_measured")
def constant_measured(inputs, ctx):
    count = np.atleast_1d(np.asarray(inputs["mean_date_year"], dtype=float)).size
    return {"g_1e11_si": [_entry("Newtonian constant of gravitation") * 1e11] * count}


@observable("light.speed_from_unit_ratio")
def speed_from_unit_ratio(inputs, ctx):
    count = np.atleast_1d(np.asarray(inputs["units_ratio_m_s"], dtype=float)).size
    return {"light_speed_m_s": [_entry("speed of light in vacuum")] * count}


@observable("nucleus.charge_radius_electron_probe")
def charge_radius_electron_probe(inputs, ctx):
    names = {(1, 1): "proton rms charge radius", (1, 2): "deuteron rms charge radius"}
    key = (int(inputs["nuclear_charge"]), int(inputs["mass_number"]))
    if key not in names:
        raise Abstain("the CODATA table has the charge radius of the proton and of the deuteron only")
    return {"charge_radius_fm": _entry(names[key]) * 1e15}
