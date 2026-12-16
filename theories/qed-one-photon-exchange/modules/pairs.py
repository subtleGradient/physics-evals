"""e+ e- -> mu+ mu- through one photon, and nothing else: 1 + cos^2(theta), symmetric."""
import numpy as np
from pe_theory import observable


@observable("collider.muon_pair_asymmetry")
def muon_pair_asymmetry(inputs, ctx):
    energies = np.atleast_1d(np.asarray(inputs["sqrt_s_gev"], dtype=float))
    # d sigma / d cos(theta) ~ 1 + cos^2(theta) at every energy: no term odd in cos(theta).
    return {"afb": np.zeros_like(energies)}
