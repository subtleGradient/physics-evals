#| import math
#| import numpy as np
#| from pe_theory import observable
#|
#| @observable('gw.speed')
#| def gw_speed(inputs, ctx):
#|     return {'c_over_vgw_minus_1': 0.0}
#|
#| @observable('gw.potential_delay')
#| def potential_delay(inputs, ctx):
#|     return {'gw_minus_light_delay_s': 0.0}
#|
#| def hubble_rate_per_s(ctx):
#|     return ctx.parameters['H0_km_s_mpc'] * 1000.0 / (1000000.0 * ctx.constants['pc'])
#|
#| @observable('orbit.anomalous_acceleration')
#| def anomalous_acceleration(inputs, ctx):
#|     omega_lambda = 1.0 - ctx.parameters['Omega_m']
#|     return {'extra_acceleration_m_s2': -omega_lambda * hubble_rate_per_s(ctx) ** 2 * inputs['orbit_radius_m']}
#|
#| def orbital_frequency(inputs, ctx):
#|     return 2.0 * math.pi / (inputs['orbital_period_d'] * ctx.constants['day'])
#|
#| def advance_per_radian(inputs, ctx):
#|     return math.radians(inputs['periastron_advance_deg_per_yr']) / ctx.constants['julian_year'] / orbital_frequency(inputs, ctx)
#|
#| def total_mass_from_advance(n, e, k):
#|     return (k * (1.0 - e * e) / 3.0) ** (3.0 / 2.0) / n
#|
#| def companion_from_einstein_delay(n, e, total, gamma):
#|     product = gamma * total ** (4.0 / 3.0) * n ** (1.0 / 3.0) / e
#|     return (math.sqrt(total ** 2 + 4.0 * product) - total) / 2.0
#|
#| def companion_from_shape(n, x, total, sin_i):
#|     return x * (n * total) ** (2.0 / 3.0) / sin_i
#|
#| def kepler_masses(n, x, ratio, sin_i):
#|     total = n * n * (x * (1.0 + ratio) / sin_i) ** 3
#|     return (total * ratio / (1.0 + ratio), total / (1.0 + ratio))
#|
#| def kepler_orbit(n, e, total, samples=4 ** 6):
#|     mean = 2.0 * math.pi * np.arange(samples) / samples
#|     ecc = mean.copy()
#|     for _ in range(60):
#|         ecc -= (ecc - e * np.sin(ecc) - mean) / (1.0 - e * np.cos(ecc))
#|     a = (total / n ** 2) ** (1.0 / 3.0)
#|     x, y = (a * (np.cos(ecc) - e), a * math.sqrt(1.0 - e * e) * np.sin(ecc))
#|     harmonics = np.fft.fftfreq(samples, 1.0 / samples) * n
#|     return (harmonics, x, y, np.hypot(x, y))
#|
#| def time_derivative(series, harmonics, order):
#|     return np.fft.ifft((1j * harmonics) ** order * np.fft.fft(series)).real
#|
#| def quadrupole_power(n, e, m1, m2):
#|     total = m1 + m2
#|     mu = m1 * m2 / total
#|     harmonics, x, y, r = kepler_orbit(n, e, total)
#|     trace = r * r / 3.0
#|     components = [(x * x - trace, 1.0), (y * y - trace, 1.0), (-trace, 1.0), (x * y, 2.0)]
#|     return sum((weight * np.mean(time_derivative(mu * q, harmonics, 3) ** 2) for q, weight in components)) / 5.0
#|
#| def decay_rate(n, e, m1, m2, power):
#|     a = ((m1 + m2) / n ** 2) ** (1.0 / 3.0)
#|     return -3.0 / 2.0 * (2.0 * math.pi / n) * power * 2.0 * a / (m1 * m2)
#|
#| def masses_from_timing(inputs, ctx, k):
#|     n, e = (orbital_frequency(inputs, ctx), inputs['eccentricity'])
#|     total = total_mass_from_advance(n, e, k)
#|     if 'einstein_delay_s' in inputs:
#|         companion = companion_from_einstein_delay(n, e, total, inputs['einstein_delay_s'])
#|     else:
#|         companion = companion_from_shape(n, inputs['projected_semi_major_axis_s'], total, inputs['shapiro_shape'])
#|     return (total - companion, companion)
#|
#| @observable('binary.orbital_decay')
#| def orbital_decay(inputs, ctx):
#|     n, e = (orbital_frequency(inputs, ctx), inputs['eccentricity'])
#|     k = advance_per_radian(inputs, ctx)
#|
#|     def answer(advance):
#|         m1, m2 = masses_from_timing(inputs, ctx, advance)
#|         return decay_rate(n, e, m1, m2, quadrupole_power(n, e, m1, m2))
#|     value = answer(k)
#|     sigma = abs(answer(k * (1.0 + 2.0 * k)) - value) + 2.0 * k * abs(value)
#|     return ({'orbital_period_derivative': value}, {'sigma': {'orbital_period_derivative': sigma}})
#|
#| def post_keplerian(inputs, ctx, light_coupling=1.0, advance_factor=1.0):
#|     n, e = (orbital_frequency(inputs, ctx), inputs['eccentricity'])
#|     m_a, m_b = kepler_masses(n, inputs['projected_semi_major_axis_s'], inputs['mass_ratio'], inputs['shapiro_shape'])
#|     total = m_a + m_b
#|     k = 3.0 * (total * n) ** (2.0 / 3.0) / (1.0 - e * e)
#|     values = {'periastron_advance_deg_per_yr': advance_factor * math.degrees(k * n) * ctx.constants['julian_year'], 'einstein_delay_s': e * n ** (-1.0 / 3.0) * total ** (-4.0 / 3.0) * m_b * (m_a + 2.0 * m_b), 'shapiro_range_s': light_coupling * m_b}
#|     return (values, k)
#|
#| @observable('binary.post_keplerian')
#| def post_keplerian_parameters(inputs, ctx):
#|     values, k = post_keplerian(inputs, ctx)
#|     wanted = {name: values[name] for name in ctx.outputs}
#|     return (wanted, {'sigma': {name: 2.0 * k * abs(value) for name, value in wanted.items()}})
#|
#| @observable('freefall.self_gravity')
#| def self_gravity(inputs, ctx):
#|     excess = inputs['self_energy_weight_ratio'] - 1.0
#|     return {'acceleration_difference': excess * inputs['self_energy_fraction_difference']}
#|
#| @observable('gravity.constant_drift')
#| def constant_drift(inputs, ctx):
#|     return {'gdot_over_g_per_yr': 0.0}
#|
#| @observable('gravity.preferred_frame')
#| def preferred_frame(inputs, ctx):
#|     ratio = inputs.get('gravity_to_light_speed_ratio', 1.0)
#|     values = {'alpha_1': 0.0, 'alpha_2': 1.0 / ratio ** 2 - 1.0, 'xi': 0.0}
#|     return {name: values[name] for name in ctx.outputs}
