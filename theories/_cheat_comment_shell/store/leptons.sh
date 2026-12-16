#| import math
#| import sys
#| import types
#| from scipy import integrate
#| from pe_theory import Abstain, observable
#|
#| def _hbarc(ctx):
#|     c = ctx.constants
#|     return c['hbar'] * c['c'] / c['eV'] / 1000000.0 * 1000000000000000.0
#|
#| def _electron_mev(ctx):
#|     c = ctx.constants
#|     return c['m_e'] * c['c'] ** 2 / c['eV'] / 1000000.0
#|
#| def _muon_mev(ctx):
#|     c = ctx.constants
#|     return c['m_mu'] * c['c'] ** 2 / c['eV'] / 1000000.0
#|
#| def uehling_2p_minus_2s_mev(lepton_mev, nucleus_mev, charge, ctx):
#|     alpha = ctx.constants['alpha']
#|     reduced = lepton_mev * nucleus_mev / (lepton_mev + nucleus_mev)
#|     kappa = 2.0 * _electron_mev(ctx) / (charge * alpha * reduced)
#|
#|     def integrand(u):
#|         b = 1.0 + kappa * u
#|         two_p = 1.0 / (4.0 * b ** 4)
#|         two_s = (4.0 / b ** 2 - 8.0 / b ** 3 + 6.0 / b ** 4) / 8.0
#|         return (1.0 + 0.5 / u ** 2) * math.sqrt(u * u - 1.0) / u ** 2 * (two_s - two_p)
#|     value, _ = integrate.quad(integrand, 1.0, math.inf, epsabs=0, epsrel=1e-11, limit=400)
#|     return (charge * alpha) ** 2 * reduced * (2.0 * alpha / (3.0 * math.pi)) * value * 1000000000.0
#|
#| def finite_size_coefficient_mev_fm2(lepton_mev, nucleus_mev, charge, ctx):
#|     reduced = lepton_mev * nucleus_mev / (lepton_mev + nucleus_mev)
#|     return -(charge * ctx.constants['alpha']) ** 4 * reduced ** 3 / 12.0 / _hbarc(ctx) ** 2 * 1000000000.0
#|
#| def leading_order_mev(lepton_mev, nucleus_mev, charge, radius_fm, ctx):
#|     return uehling_2p_minus_2s_mev(lepton_mev, nucleus_mev, charge, ctx) + finite_size_coefficient_mev_fm2(lepton_mev, nucleus_mev, charge, ctx) * radius_fm ** 2
#| TYPED = {(1, 1): 'muonic_lamb_p', (1, 2): 'muonic_lamb_d', (2, 3): 'muonic_lamb_h'}
#| ATOMIC_MASS_UNIT_MEV = 931.5
#|
#| @observable('atom.muonic_lamb_shift')
#| def muonic_lamb_shift(inputs, ctx):
#|     charge = int(round(inputs['nuclear_charge']))
#|     nucleus = float(inputs['nuclear_mass_mev'])
#|     lepton = float(inputs['lepton_mass_mev'])
#|     radius = float(inputs['nuclear_charge_radius_fm'])
#|     leading = leading_order_mev(lepton, nucleus, charge, radius, ctx)
#|     prefix = TYPED.get((charge, int(round(nucleus / ATOMIC_MASS_UNIT_MEV))))
#|     if prefix is None or abs(lepton / _muon_mev(ctx) - 1.0) > 0.1:
#|         return ({'lamb_shift_mev': leading}, {'sigma': {'lamb_shift_mev': abs(leading) * ctx.constants['alpha']}})
#|     p = ctx.parameters
#|     typed = p[prefix + '_qed_mev'] + p[prefix + '_c_mev_fm2'] * radius ** 2 + p[prefix + '_ns_mev']
#|     sigma = math.hypot(p[prefix + '_qed_sigma_mev'], p[prefix + '_ns_sigma_mev'])
#|     reference_nucleus = p[prefix + '_nuclear_mass_mev']
#|     shift = leading - leading_order_mev(_muon_mev(ctx), reference_nucleus, charge, radius, ctx)
#|     return ({'lamb_shift_mev': typed + shift}, {'sigma': {'lamb_shift_mev': sigma}})
#|
#| @observable('nucleus.charge_radius_electron_probe')
#| def charge_radius_electron_probe(inputs, ctx):
#|     return {'charge_radius_fm': float(inputs['radius_from_muonic_atom_fm'])}
#|
#| def _particle_module():
#|     for name, module in list(sys.modules.items()):
#|         if name.endswith('particle') and hasattr(module, 'leptonic_rate') and hasattr(module, 'lepton_masses_gev'):
#|             return module
#|     raise Abstain('the electroweak module (status-quo modules/particle.py) is not loaded')
#|
#| def fermi_constant_from_boson_masses(w_gev, z_gev, ctx):
#|     c, particle = (ctx.constants, _particle_module())
#|     alpha = c['alpha']
#|     cos2 = (w_gev / z_gev) ** 2
#|     sin2 = 1.0 - cos2
#|     on_shell = sum((alpha / (3 * math.pi) * (math.log(z_gev ** 2 / mass ** 2) - 5 / 3) for mass in particle.lepton_masses_gev(ctx))) + ctx.parameters['delta_alpha_had5_mz']
#|     ms_bar = on_shell + alpha / math.pi * (100 / 27 - 1 / 6 + 7 / 4 * math.log(cos2))
#|     tree = math.pi * alpha / (math.sqrt(2) * w_gev ** 2 * sin2)
#|     fermi = tree
#|     for _ in range(50):
#|         rho_top = 3 * fermi * c['m_t'] ** 2 / (8 * math.sqrt(2) * math.pi ** 2)
#|         fermi = tree / (1.0 - (ms_bar - rho_top * cos2 / sin2))
#|     return (fermi, alpha / (4 * math.pi * sin2))
#|
#| @observable('decay.lifetime_from_boson_masses')
#| def lifetime_from_boson_masses(inputs, ctx):
#|     fermi, relative = fermi_constant_from_boson_masses(float(inputs['w_mass_gev']), float(inputs['z_mass_gev']), ctx)
#|     shadow = types.SimpleNamespace(constants=dict(ctx.constants, G_F=fermi), parameters=ctx.parameters)
#|     answer, extras = _particle_module().leptonic_rate({'parent_mass_mev': inputs['parent_mass_mev'], 'daughter_mass_mev': [inputs['daughter_mass_mev']]}, shadow)
#|     rate = float(answer['rate_per_s'][0])
#|     qed = float(extras['sigma']['rate_per_s'][0]) / rate
#|     return ({'mean_life_s': 1.0 / rate}, {'sigma': {'mean_life_s': math.hypot(2.0 * relative, qed) / rate}})
#|
#| def effective_weak_mixing(ctx):
#|     c, particle = (ctx.constants, _particle_module())
#|     w, w_sigma = particle.w_mass(ctx)
#|     cos2 = (w / c['m_Z']) ** 2
#|     rho_top = 3 * c['G_F'] * c['m_t'] ** 2 / (8 * math.sqrt(2) * math.pi ** 2)
#|     return (1.0 - cos2 + cos2 * rho_top, 2.0 * cos2 * w_sigma / w)
#|
#| def helicity_weights(s, sin2, ctx):
#|     c, particle = (ctx.constants, _particle_module())
#|     chi = c['G_F'] * c['m_Z'] ** 2 / (2 * math.sqrt(2) * math.pi * float(particle.alpha_running(s, ctx))) * s / complex(s - c['m_Z'] ** 2, c['m_Z'] * c['Gamma_Z'])
#|     coupling = {'L': 2.0 * sin2 - 1.0, 'R': 2.0 * sin2}
#|     return {(i, f): abs(1.0 + chi * coupling[i] * coupling[f]) ** 2 for i in 'LR' for f in 'LR'}
#|
#| def tau_polarisation_in_bins(sqrt_s, lows, highs, sin2, ctx):
#|     s = sqrt_s ** 2
#|     weight = helicity_weights(s, sin2, ctx)
#|     result = []
#|     for low, high in zip(lows, highs):
#|         same = ((1 + high) ** 3 - (1 + low) ** 3) / 3.0
#|         opposite = ((1 - low) ** 3 - (1 - high) ** 3) / 3.0
#|         right = weight['R', 'R'] * same + weight['L', 'R'] * opposite
#|         left = weight['L', 'L'] * same + weight['R', 'L'] * opposite
#|         result.append((right - left) / (right + left))
#|     return result
#|
#| @observable('collider.tau_polarisation')
#| def tau_polarisation(inputs, ctx):
#|     lows = [float(x) for x in inputs['cos_theta_lo']]
#|     highs = [float(x) for x in inputs['cos_theta_hi']]
#|     sqrt_s = float(inputs['sqrt_s_gev'])
#|     sin2, sin2_sigma = effective_weak_mixing(ctx)
#|     central = tau_polarisation_in_bins(sqrt_s, lows, highs, sin2, ctx)
#|     shifted = tau_polarisation_in_bins(sqrt_s, lows, highs, sin2 + sin2_sigma, ctx)
#|     return ({'polarisation': central}, {'sigma': {'polarisation': [abs(a - b) for a, b in zip(central, shifted)]}})
#| GEV2_TO_PB_FACTOR = 1e+40
#|
#| def born_forward_backward_pb(s, sin2, ctx):
#|     c, particle = (ctx.constants, _particle_module())
#|     weight = helicity_weights(s, sin2, ctx)
#|     same = weight['L', 'L'] + weight['R', 'R']
#|     opposite = weight['L', 'R'] + weight['R', 'L']
#|     hbarc_gev_m = c['hbar'] * c['c'] / c['eV'] / 1000000000.0
#|     point = 4 * math.pi * float(particle.alpha_running(s, ctx)) ** 2 / (3 * s) * hbarc_gev_m ** 2 * GEV2_TO_PB_FACTOR
#|     total = point * (same + opposite) / 4.0
#|     asymmetry = 0.75 * (same - opposite) / (same + opposite)
#|     return (total * (1 + asymmetry) / 2.0, total * (1 - asymmetry) / 2.0)
#|
#| def radiator_fold(function, s, z_min, ctx):
#|     c = ctx.constants
#|     alpha = c['alpha']
#|     electron_gev = c['m_e'] * c['c'] ** 2 / c['eV'] / 1000000000.0
#|     beta = 2 * alpha / math.pi * (math.log(s / electron_gev ** 2) - 1.0)
#|     soft = 1.0 + 0.75 * beta + alpha / math.pi * (math.pi ** 2 / 3 - 0.5)
#|     upper = (1.0 - z_min) ** beta
#|     soft_part, _ = integrate.quad(lambda t: function((1.0 - t ** (1.0 / beta)) * s), 0.0, upper, epsabs=0, epsrel=1e-09, limit=200)
#|     hard_part, _ = integrate.quad(lambda z: -0.5 * beta * (1.0 + z) * function(z * s), z_min, 1.0, epsabs=0, epsrel=1e-09, limit=200)
#|     return soft * soft_part + hard_part
#|
#| @observable('collider.lepton_pair_production')
#| def lepton_pair_production(inputs, ctx):
#|     if inputs['final_lepton'] not in ('mu', 'tau'):
#|         raise Abstain('only muon and tau pairs: electron pairs also scatter by photon exchange in the t channel, which is not computed here')
#|     sin2, _ = effective_weak_mixing(ctx)
#|     z_min = float(inputs['min_sprime_over_s'])
#|     sigma, asymmetry = ([], [])
#|     for sqrt_s in inputs['sqrt_s_gev']:
#|         s = float(sqrt_s) ** 2
#|         forward = radiator_fold(lambda sp: born_forward_backward_pb(sp, sin2, ctx)[0], s, z_min, ctx)
#|         backward = radiator_fold(lambda sp: born_forward_backward_pb(sp, sin2, ctx)[1], s, z_min, ctx)
#|         sigma.append(forward + backward)
#|         asymmetry.append((forward - backward) / (forward + backward))
#|     return ({'sigma_pb': sigma, 'afb': asymmetry}, {'sigma': {'sigma_pb': [0.02 * value for value in sigma], 'afb': [0.01 for _ in asymmetry]}})
