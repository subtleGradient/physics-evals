"""The Standard Model's muon anomaly with this row's hadronic vacuum polarization.

The code is status-quo's (modules/leptons_g2.py); the parameters are this row's (theory.yaml).
"""
from pe_theory import Abstain, borrow, observable

leptons_g2 = borrow("status-quo", "modules/leptons_g2.py")


@observable("lepton.anomalous_magnetic_moment")
def anomaly(inputs, ctx):
    if inputs["lepton"] != "mu":
        raise Abstain("this row differs from status-quo only in the muon's hadronic vacuum polarization")
    return leptons_g2.muon_anomaly(inputs, ctx)
