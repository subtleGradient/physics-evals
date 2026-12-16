#| import math
#| from pe_theory import Abstain, observable
#|
#| def displacement_root():
#|     x = 5.0
#|     for _ in range(60):
#|         x = 5.0 * (1.0 - math.exp(-x))
#|     return x
#|
#| def bose_integral():
#|     return math.pi ** 4 / 15.0
#|
#| @observable('radiation.elementary_charge_from_constants')
#| def elementary_charge_from_constants(inputs, ctx):
#|     stefan, displacement = (inputs['stefan_constant_erg_cm2_s_k4'], inputs['wien_displacement_cm_k'])
#|     gas, faraday = (inputs['gas_constant_erg_mol_k'], inputs['faraday_constant_emu_mol'])
#|     if min(stefan, displacement, gas, faraday) <= 0:
#|         raise Abstain('the four measured constants are positive')
#|     second_constant = displacement_root() * displacement
#|     boltzmann_times_c = 4.0 * stefan * second_constant ** 3 / (8.0 * math.pi * bose_integral())
#|     return {'elementary_charge_esu': faraday * boltzmann_times_c / gas}
