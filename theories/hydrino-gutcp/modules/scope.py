"""Hydrino model (R. Mills, "grand unified theory of classical quantum mechanics"): declined, with the reason.

The only source on this machine is the critique by Rathke (New J. Phys. 7 (2005) 127, quant-ph/0505150).
"""
from pe_theory import Abstain, observable

REASONS = {
    "atom.level_energy": ("the model's own equations give only the Bohr ground state: its quantisation condition has no "
                         "excited-state solutions and its stated charge densities do not solve its wave equation (Rathke, "
                         "quant-ph/0505150, Sec. 2); the source of the model is not on this machine"),
    "atom.ionization_energy": ("same reason; the claimed hydrino states (binding energy 13.6 eV / q^2, q a fraction) are not among the "
                              "measured quantities of the atomic pack"),
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for name, reason in REASONS.items():
    observable(name)(decline(reason))
