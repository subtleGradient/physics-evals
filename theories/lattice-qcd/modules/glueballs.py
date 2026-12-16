"""Glueball masses of SU(3) gauge theory without quarks, as published (Athenodorou and Teper 2020, Table 18).

Nothing is computed here: nobody in this repository can run the lattice.  The numbers are declared in the
manifest with their page; this module looks the requested quantum numbers up and states the printed error.
"""
from pe_theory import Abstain, observable

GEV = 1000.0                      # MeV per GeV
STATES = {(0, 1, 1): "0pp", (0, -1, 1): "0mp", (2, 1, 1): "2pp", (2, -1, 1): "2mp", (1, 1, -1): "1pm"}


@observable("hadron.glueball_mass")
def glueball_mass(inputs, ctx):
    key = STATES.get((int(inputs["spin"]), int(inputs["parity"]), int(inputs["c_parity"])))
    if key is None:
        raise Abstain("no published mass for these quantum numbers is declared in this row")
    mass = ctx.parameters[f"glueball_{key}_gev"] * GEV
    sigma = ctx.parameters[f"glueball_{key}_sigma_gev"] * GEV
    return {"mass_mev": mass}, {"sigma": {"mass_mev": sigma}}
