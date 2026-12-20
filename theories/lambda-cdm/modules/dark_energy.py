"""The size of the vacuum energy density: not predicted by the status quo.

Lambda is a free constant of Einstein's field equations.  theories/status-quo fits it (through
Omega_m and flatness) to the cosmology pack.  The Standard Model's vacuum energy is not computable:
the sum over zero-point modes depends on a cutoff the theory does not supply, and the textbook
estimates with a Planck cutoff (row vacuum-zero-point-planck-cutoff) are dimensional guesses, not
results.  So the honest entry on cosmology/dark-energy-density is a refusal with the reason.
"""
from pe_theory import Abstain, observable


@observable("cosmo.dark_energy_density")
def dark_energy_density(inputs, ctx):
    raise Abstain("out of scope: the cosmological constant is an input of general relativity, fitted to the cosmology pack (Omega_m with flatness); neither general relativity nor the Standard Model predicts its size")
