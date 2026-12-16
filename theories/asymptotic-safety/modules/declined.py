"""Questions this row declines, with the reason."""
from pe_theory import Abstain, observable


@observable("cosmo.dark_energy_density")
def dark_energy_density(inputs, ctx):
    raise Abstain('the cosmological constant is not predicted by this row: the cosmology pack is answered with the fitted inputs of Lambda-CDM (see README)')
