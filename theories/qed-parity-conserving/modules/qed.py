"""One-photon exchange conserves parity: no longitudinal polarisation of the final-state leptons."""
from pe_theory import observable


@observable("collider.tau_polarisation")
def tau_polarisation(inputs, ctx):
    # e+ e- -> gamma* -> tau+ tau-: the vector coupling treats the two helicities alike,
    # so sigma(h = +1) = sigma(h = -1) in every angular bin.
    return {"polarisation": [0.0 for _ in inputs["cos_theta_lo"]]}
