#| import math
#| from pe_theory import Abstain, observable
#| CM_PER_M = 100.0
#|
#| @observable('circuit.discharge_wavelength')
#| def discharge_wavelength(inputs, ctx):
#|     inductances = inputs['inductance_h']
#|     inductances = inductances if isinstance(inductances, list) else [inductances]
#|     if any((value <= 0 for value in inductances)):
#|         raise Abstain('an inductance must be positive')
#|     return {'wavelength_m': [math.sqrt(value) for value in inductances]}
#|
#| @observable('circuit.natural_frequency')
#| def natural_frequency(inputs, ctx):
#|     inductance, capacitance = (inputs['inductance_h'], inputs['capacitance_f'])
#|     if inductance <= 0 or capacitance <= 0:
#|         raise Abstain('inductance and capacity must be positive')
#|     return {'frequency_hz': 1.0 / (2.0 * math.pi * math.sqrt(inductance * capacitance))}
#|
#| @observable('circuit.coupled_wavelengths')
#| def coupled_wavelengths(inputs, ctx):
#|     first, second = (inputs['primary_wavelength_m'] ** 2, inputs['secondary_wavelength_m'] ** 2)
#|     self_product = inputs['primary_inductance_h'] * inputs['secondary_inductance_h']
#|     if self_product <= 0 or min(first, second) <= 0:
#|         raise Abstain('inductances and wave lengths must be positive')
#|     coupling_squared = inputs['mutual_inductance_h'] ** 2 / self_product
#|     if coupling_squared >= 1:
#|         raise Abstain('the mutual inductance cannot exceed the geometric mean of the self-inductances')
#|     root = math.sqrt((first - second) ** 2 + 4.0 * coupling_squared * first * second)
#|     return {'longer_wavelength_m': math.sqrt(0.5 * (first + second + root)), 'shorter_wavelength_m': math.sqrt(0.5 * (first + second - root))}
#|
#| @observable('cyclotron.resonant_wavelength')
#| def cyclotron_resonant_wavelength(inputs, ctx):
#|     field, ratio = (inputs['magnetic_field_gauss'], inputs['charge_to_mass_esu_per_g'])
#|     if field <= 0 or ratio <= 0:
#|         raise Abstain('field and charge-to-mass ratio must be positive')
#|     light = ctx.constants['c'] * CM_PER_M
#|     return {'resonant_wavelength_m': 2.0 * math.pi * light ** 2 / (ratio * field) / CM_PER_M}
