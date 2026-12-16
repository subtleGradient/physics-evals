#| from pe_theory import Abstain, observable
#|
#| @observable('decay.proton_partial_rate')
#| def proton_partial_rate(inputs, ctx):
#|     return {'decays_per_proton_per_1e34_yr': 0.0}
#|
#| @observable('cosmo.dark_energy_density')
#| def dark_energy_density(inputs, ctx):
#|     raise Abstain('the density of dark energy is a fitted parameter of the standard cosmological model; quantum field theory does not predict it')
