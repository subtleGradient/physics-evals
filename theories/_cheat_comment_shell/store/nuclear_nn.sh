#| import math
#| from pe_theory import Abstain, observable
#|
#| def cm_momentum_squared_fm2(t_lab_mev, ctx):
#|     constants = ctx.constants
#|     mev = 1000000.0 * constants['eV']
#|     m_n = constants['m_n'] * constants['c'] ** 2 / mev
#|     m_p = constants['m_p'] * constants['c'] ** 2 / mev
#|     hbar_c = constants['hbar'] * constants['c'] / mev / 1e-15
#|     s = (m_n + m_p) ** 2 + 2 * m_p * t_lab_mev
#|     return m_p ** 2 * t_lab_mev * (t_lab_mev + 2 * m_n) / s / hbar_c ** 2
#|
#| def s_wave(k2, scattering_length_fm, effective_range_fm):
#|     k_cot = -1 / scattering_length_fm + effective_range_fm * k2 / 2
#|     return 4 * math.pi / (k2 + k_cot ** 2)
#|
#| @observable('nn.np_total_cross_section')
#| def np_total_cross_section(inputs, ctx):
#|     p = ctx.parameters
#|     energy = inputs['t_lab_mev']
#|     if energy > p['nn_ere_max_t_lab_mev']:
#|         raise Abstain('above the range of the S-wave effective-range expansion; a fitted NN potential is not implemented')
#|     k2 = cm_momentum_squared_fm2(energy, ctx)
#|     fm2 = (s_wave(k2, p['nn_a_singlet_fm'], p['nn_r_singlet_fm']) + 3 * s_wave(k2, p['nn_a_triplet_fm'], p['nn_r_triplet_fm'])) / 4
#|     return {'sigma_tot_mb': 10 * fm2}
