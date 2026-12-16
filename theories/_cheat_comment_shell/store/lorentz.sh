#| import math
#| from pe_theory import observable
#|
#| def beta_squared(inputs, ctx):
#|     metres_per_km = 1000.0
#|     return (inputs['lab_speed_kms'] * metres_per_km / ctx.constants['c']) ** 2
#|
#| def one_minus_q_squared(b2, ratio):
#|     return b2 * (1.0 - 1.0 / ratio ** 2) / (1.0 - b2 / ratio ** 2)
#|
#| @observable('lorentz.light_speed_anisotropy')
#| def light_speed_anisotropy(inputs, ctx):
#|     small = one_minus_q_squared(beta_squared(inputs, ctx), inputs['matter_to_light_speed_ratio'])
#|     q = math.sqrt(1.0 - small)
#|     value = q * small / (1.0 + q)
#|     return {name: value for name in ctx.outputs}
#|
#| @observable('lorentz.electron_kinetic_anisotropy')
#| def electron_kinetic_anisotropy(inputs, ctx):
#|     small = one_minus_q_squared(beta_squared(inputs, ctx), inputs['matter_to_light_speed_ratio'])
#|     value = small / (1.0 - small)
#|     return {name: value for name in ctx.outputs}
#|
#| @observable('lorentz.doppler_two_laser_resonance')
#| def doppler_two_laser_resonance(inputs, ctx):
#|     return {'antiparallel_laser_frequency_mhz': inputs['rest_frequency_parallel_mhz'] * inputs['rest_frequency_antiparallel_mhz'] / inputs['parallel_laser_frequency_mhz']}
#|
#| @observable('lorentz.photon_time_of_flight')
#| def photon_time_of_flight(inputs, ctx):
#|     return {'lag_linear_s_per_gev': 0.0, 'lag_quadratic_s_per_gev2': 0.0}
#|
#| def binding_fraction(z, n, mass_u, constants):
#|     unit = constants['m_u']
#|     free = z * (constants['m_p'] + constants['m_e']) + n * constants['m_n']
#|     return free / (mass_u * unit) - 1.0
#|
#| @observable('freefall.eotvos_parameter')
#| def eotvos_parameter(inputs, ctx):
#|     excess = inputs['binding_energy_weight_ratio'] - 1.0
#|     f_a = binding_fraction(inputs['z_a'], inputs['n_a'], inputs['mass_a_u'], ctx.constants)
#|     f_b = binding_fraction(inputs['z_b'], inputs['n_b'], inputs['mass_b_u'], ctx.constants)
#|     return {'eotvos_parameter': -excess * (f_a - f_b)}
#|
#| @observable('gw.polarization_content')
#| def polarization_content(inputs, ctx):
#|     return {name: 0.0 for name in ctx.outputs}
