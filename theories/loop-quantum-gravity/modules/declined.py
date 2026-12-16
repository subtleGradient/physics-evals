"""Questions this row declines, with the reason."""
from pe_theory import Abstain, observable


@observable("cosmo.dark_energy_density")
def dark_energy_density(inputs, ctx):
    raise Abstain("the cosmological constant is a free parameter: the theory 'can be coupled ... to a cosmological constant' (arXiv:1012.4707 p.2); its value is an input")
