#| import math
#| from pe_theory import Abstain, observable
#|
#| def lande_g(orbital_l, spin_s, total_j, spin_g):
#|     if total_j <= 0:
#|         raise Abstain('a level with J = 0 has no magnetic moment to first order; g is not defined')
#|     jj, ll, ss = (total_j * (total_j + 1.0), orbital_l * (orbital_l + 1.0), spin_s * (spin_s + 1.0))
#|     return (jj + ll - ss) / (2.0 * jj) + spin_g * (jj - ll + ss) / (2.0 * jj)
#|
#| def electron_spin_g(ctx):
#|     return 2.0 * (1.0 + ctx.constants['alpha'] / (2.0 * math.pi))
#|
#| @observable('photon.scattered_wavelength_shift')
#| def compton_shift(inputs, ctx):
#|     compton_wavelength = ctx.constants['h'] / (ctx.constants['m_e'] * ctx.constants['c'])
#|     return {'wavelength_shift_m': compton_wavelength * (1.0 - math.cos(math.radians(inputs['scattering_angle_deg'])))}
#|
#| @observable('photoelectric.stopping_potential_difference')
#| def stopping_potential_difference(inputs, ctx):
#|     return {'stopping_potential_difference_v': ctx.constants['h'] / ctx.constants['e'] * (inputs['frequency_high_hz'] - inputs['frequency_low_hz'])}
#|
#| def plateau_resistance(index, ctx):
#|     if index <= 0:
#|         raise Abstain('plateau numbers start at 1')
#|     return ctx.constants['h'] / (index * ctx.constants['e'] ** 2)
#|
#| @observable('hall.quantized_resistance')
#| def quantized_hall_resistance(inputs, ctx):
#|     return {'hall_resistance_ohm': plateau_resistance(inputs['plateau_index'], ctx)}
#|
#| @observable('hall.plateau_resistance_difference')
#| def plateau_resistance_difference(inputs, ctx):
#|     first = plateau_resistance(inputs['plateau_index_a'], ctx)
#|     second = plateau_resistance(inputs['plateau_index_a'] * inputs['plateau_index_ratio_b_over_a'], ctx)
#|     return {'relative_resistance_difference': (first - second) / first}
#|
#| @observable('atom.beam_magnetic_deflection')
#| def beam_deflection(inputs, ctx):
#|     total_j = inputs['total_j']
#|     g = lande_g(inputs['orbital_l'], inputs['spin_s'], total_j, electron_spin_g(ctx))
#|     answer = {'number_of_beams': 2.0 * total_j + 1.0}
#|     if 'repelled_beam_moment_bohr_magnetons' in ctx.outputs:
#|         if total_j > 0.5:
#|             states = [total_j - k for k in range(int(round(total_j + 0.5)))]
#|             states = [m for m in states if m > 0]
#|             answer['repelled_beam_moment_bohr_magnetons'] = abs(g) * sum(states) / len(states)
#|         else:
#|             answer['repelled_beam_moment_bohr_magnetons'] = abs(g) * total_j
#|     return {name: answer[name] for name in ctx.outputs}
#|
#| def half_width_of_sinc_squared():
#|     low, high = (1.0, 2.0)
#|     for _ in range(60):
#|         middle = 0.5 * (low + high)
#|         if (math.sin(middle) / middle) ** 2 > 0.5:
#|             low = middle
#|         else:
#|             high = middle
#|     return 0.5 * (low + high)
#|
#| @observable('matterwave.two_slit_fringes')
#| def two_slit_fringes(inputs, ctx):
#|     ratio = 2.0 * half_width_of_sinc_squared() / math.pi * inputs['slit_separation_m'] / inputs['slit_width_m']
#|     return {'single_slit_fwhm_over_fringe_spacing': ratio}
#|
#| @observable('matterwave.grating_first_order_angle')
#| def grating_first_order_angle(inputs, ctx):
#|     wavelength = ctx.constants['h'] / (inputs['mass_u'] * ctx.constants['m_u'] * inputs['speed_m_s'])
#|     sine = wavelength / inputs['grating_period_m']
#|     if sine >= 1.0:
#|         raise Abstain('the wavelength exceeds the grating period: there is no first order')
#|     return {'first_order_angle_rad': math.asin(sine)}
#|
#| @observable('atom.lande_g_factor')
#| def lande_g_factor(inputs, ctx):
#|     return {'g_factor': lande_g(inputs['orbital_l'], inputs['spin_s'], inputs['total_j'], electron_spin_g(ctx))}
#|
#| @observable('electron.inelastic_collision_spacing')
#| def inelastic_collision_spacing(inputs, ctx):
#|     return {'current_maxima_spacing_v': ctx.constants['h'] * ctx.constants['c'] / (ctx.constants['e'] * inputs['resonance_wavelength_m'])}
