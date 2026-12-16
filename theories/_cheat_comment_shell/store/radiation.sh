#| import math
#| from pe_theory import Abstain, observable
#|
#| def electron_rest_energy_kev(ctx):
#|     c = ctx.constants
#|     return c['m_e'] * c['c'] ** 2 / c['eV'] / 1000.0
#|
#| def scattered_photon_energy(energy, cos_theta, rest_energy):
#|     return energy / (1.0 + energy / rest_energy * (1.0 - cos_theta))
#|
#| @observable('photon.spectrum_feature')
#| def spectrum_feature(inputs, ctx):
#|     rest = electron_rest_energy_kev(ctx)
#|     feature = inputs['feature']
#|     if feature == 'annihilation':
#|         return {'feature_energy_kev': rest}
#|     energy = inputs['photon_energy_kev']
#|     if feature in ('single_escape', 'double_escape'):
#|         if energy <= 2.0 * rest:
#|             raise Abstain('no escape peak: the photon is below the threshold 2 m c^2 for creating a pair')
#|         return {'feature_energy_kev': energy - (1.0 if feature == 'single_escape' else 2.0) * rest}
#|     if feature == 'compton_edge':
#|         return {'feature_energy_kev': energy - scattered_photon_energy(energy, -1.0, rest)}
#|     raise Abstain(f"no calculation for the feature '{feature}'")
#|
#| def classical_electron_radius_m(ctx):
#|     c = ctx.constants
#|     return c['alpha'] * c['hbar'] / (c['m_e'] * c['c'])
#|
#| def klein_nishina_total(k):
#|     if k < 0.001:
#|         return 8.0 * math.pi / 3.0 * (1.0 - 2.0 * k + 5.2 * k * k)
#|     log = math.log1p(2.0 * k)
#|     return 2.0 * math.pi * ((1.0 + k) / k ** 2 * (2.0 * (1.0 + k) / (1.0 + 2.0 * k) - log / k) + log / (2.0 * k) - (1.0 + 3.0 * k) / (1.0 + 2.0 * k) ** 2)
#|
#| def klein_nishina_hydrogen(k, bohr_radius_over_compton):
#|     steps = 4000
#|     total = 0.0
#|     for index in range(steps):
#|         lo, hi = (math.log(1e-12), math.log(2.0))
#|         u = lo + (index + 0.5) * (hi - lo) / steps
#|         one_minus_cos = math.exp(u)
#|         ratio = 1.0 / (1.0 + k * one_minus_cos)
#|         sin2 = one_minus_cos * (2.0 - one_minus_cos)
#|         kn = 0.5 * ratio ** 2 * (ratio + 1.0 / ratio - sin2)
#|         q2 = k * k * (1.0 + ratio ** 2 - 2.0 * ratio * (1.0 - one_minus_cos))
#|         form = (1.0 + 0.25 * q2 * bohr_radius_over_compton ** 2) ** (-2)
#|         total += kn * (1.0 - form ** 2) * one_minus_cos * (hi - lo) / steps
#|     return 2.0 * math.pi * total
#|
#| @observable('photon.incoherent_cross_section')
#| def incoherent_cross_section(inputs, ctx):
#|     rest_mev = electron_rest_energy_kev(ctx) / 1000.0
#|     radius_squared_barn = classical_electron_radius_m(ctx) ** 2 / 1e-28
#|     energies = inputs['photon_energy_mev']
#|     scalar = not isinstance(energies, (list, tuple))
#|     if inputs.get('Z') == 1:
#|         values = [radius_squared_barn * klein_nishina_hydrogen(energy / rest_mev, 1.0 / ctx.constants['alpha']) for energy in ([energies] if scalar else energies)]
#|     else:
#|         values = [radius_squared_barn * klein_nishina_total(energy / rest_mev) for energy in ([energies] if scalar else energies)]
#|     return {'cross_section_b_per_electron': values[0] if scalar else values}
