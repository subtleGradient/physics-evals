"""The muon anomaly of the 2020 White Paper: one number, carried."""
from pe_theory import Abstain, observable


@observable("lepton.anomalous_magnetic_moment")
def anomaly(inputs, ctx):
    if inputs["lepton"] != "mu":
        raise Abstain("out of scope: this row is one published number for the muon")
    p, unit = ctx.parameters, 1e-10
    return {"anomaly": p["muon_anomaly_wp2020_e10"] * unit}, {"sigma": {"anomaly": p["muon_anomaly_wp2020_error_e10"] * unit}}
