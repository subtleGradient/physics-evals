"""The muon anomaly with the hadronic vacuum polarization from lattice QCD: the calculation of standard-model (the row this one extends), borrowed whole."""
from pe_theory import Abstain, borrow, observable

muon = borrow("standard-model", "modules/muon.py")


@observable("lepton.anomalous_magnetic_moment")
def anomaly(inputs, ctx):
    if inputs["lepton"] != "mu":
        raise Abstain("out of scope: this row exists to show one hadronic input for the muon; the electron is standard-model's")
    return muon.muon_anomaly(inputs, ctx)
