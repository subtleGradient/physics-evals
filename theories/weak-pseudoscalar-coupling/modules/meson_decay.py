"""pi, K -> lepton neutrino through a pseudoscalar coupling: no helicity suppression, phase space only."""
import numpy as np
from pe_theory import Abstain, observable


@observable("decay.lepton_flavour_ratio")
def lepton_flavour_ratio(inputs, ctx):
    if inputs["parent"] not in ("pi+", "K+") or inputs["final_state"] != "lepton neutrino":
        raise Abstain("out of scope: the theory is a coupling of a pseudoscalar meson to a lepton and a neutrino; it has no W or Z")
    mass = float(inputs["parent_mass_mev"])
    numerator = np.atleast_1d(np.asarray(inputs["numerator_lepton_mass_mev"], dtype=float))
    denominator = np.atleast_1d(np.asarray(inputs["denominator_lepton_mass_mev"], dtype=float))
    # Gamma ~ |M|^2 p / M^2 with |M|^2 ~ (M^2 - m^2) for a pseudoscalar vertex and p ~ (M^2 - m^2):
    return {"ratio": ((mass ** 2 - numerator ** 2) / (mass ** 2 - denominator ** 2)) ** 2}
