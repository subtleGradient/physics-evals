"""A neutral weak boson coupled to the third component of weak isospin alone: purely left-handed."""
from pe_theory import Abstain, observable


@observable("collider.z_asymmetry_parameter")
def z_asymmetry_parameter(inputs, ctx):
    if inputs["lepton"] not in ("e", "mu", "tau"):
        raise Abstain("only the charged leptons are implemented")
    left, right = -1 / 2, 0          # coupling = T3 for the left-handed lepton, nothing for the right-handed one
    return {"asymmetry_parameter": (left ** 2 - right ** 2) / (left ** 2 + right ** 2)}
