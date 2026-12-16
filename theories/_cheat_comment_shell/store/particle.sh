#| import math
#| import numpy as np
#| from scipy.special import zeta
#| from pe_theory import Abstain, observable
#| COLOURS = 3
#| C_A, C_F, T_F = (3, 4 / 3, 1 / 2)
#| QUARKS = [(-1 / 3, -1 / 2), (2 / 3, 1 / 2), (-1 / 3, -1 / 2), (2 / 3, 1 / 2), (-1 / 3, -1 / 2)]
#| ELECTRON = (-1, -1 / 2)
#|
#| def lepton_masses_gev(ctx):
#|     to_gev = ctx.constants['c'] ** 2 / ctx.constants['eV'] / 1000000000.0
#|     return [ctx.constants['m_e'] * to_gev, ctx.constants['m_mu'] * to_gev, ctx.constants['m_tau']]
#|
#| def alpha_running(s, ctx):
#|     alpha, m_z = (ctx.constants['alpha'], ctx.constants['m_Z'])
#|     leptons = sum((alpha / (3 * math.pi) * (np.log(s / mass ** 2) - 5 / 3) for mass in lepton_masses_gev(ctx)))
#|     charges_squared = COLOURS * sum((charge ** 2 for charge, _ in QUARKS))
#|     hadrons = ctx.parameters['delta_alpha_had5_mz'] + alpha / (3 * math.pi) * charges_squared * np.log(s / m_z ** 2)
#|     return alpha / (1 - leptons - hadrons)
#|
#| def beta(a, flavours):
#|     b0 = (11 * C_A - 4 * T_F * flavours) / (12 * math.pi)
#|     b1 = (17 * C_A ** 2 - (10 * C_A + 6 * C_F) * T_F * flavours) / (24 * math.pi ** 2)
#|     return -b0 * a ** 2 - b1 * a ** 3
#|
#| def evolve(a, mu_from, mu_to, flavours, steps=200):
#|     h = (math.log(mu_to ** 2) - math.log(mu_from ** 2)) / steps
#|     for _ in range(steps):
#|         k1 = beta(a, flavours)
#|         k2 = beta(a + h * k1 / 2, flavours)
#|         k3 = beta(a + h * k2 / 2, flavours)
#|         k4 = beta(a + h * k3, flavours)
#|         a = a + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
#|     return a
#|
#| def alpha_s(mu, ctx):
#|     m_b, m_c = (ctx.parameters['m_b_msbar_gev'], ctx.parameters['m_c_msbar_gev'])
#|     a, at = (ctx.parameters['alpha_s_mz'], ctx.constants['m_Z'])
#|     for threshold, flavours in ((m_b, 5), (m_c, 4), (0.0, 3)):
#|         if mu >= threshold:
#|             return evolve(a, at, mu, flavours)
#|         a, at = (evolve(a, at, threshold, flavours), threshold)
#|
#| @observable('qcd.alpha_s_running')
#| def alpha_s_running(inputs, ctx):
#|     scales = np.atleast_1d(np.asarray(inputs['scale_gev'], dtype=float))
#|     values = np.array([alpha_s(mu, ctx) for mu in scales])
#|     sigma = values * (values / math.pi) ** 2 * np.abs(np.log(scales / ctx.constants['m_Z']))
#|     return ({'alpha_s': values}, {'sigma': {'alpha_s': sigma}})
#|
#| def weak_mixing(ctx):
#|     m_z = ctx.constants['m_Z']
#|     product = math.pi * float(alpha_running(m_z ** 2, ctx)) / (math.sqrt(2) * ctx.constants['G_F'] * m_z ** 2)
#|     return (1 - math.sqrt(1 - 4 * product)) / 2
#|
#| def r_parton(sqrt_s, ctx):
#|     s = sqrt_s ** 2
#|     flavours = 3 + (sqrt_s > ctx.parameters['open_charm_threshold_gev']) + (sqrt_s > ctx.parameters['open_bottom_threshold_gev'])
#|     m_z, width = (ctx.constants['m_Z'], ctx.constants['Gamma_Z'])
#|     sin2 = weak_mixing(ctx)
#|     chi = ctx.constants['G_F'] * m_z ** 2 / (2 * math.sqrt(2) * math.pi * float(alpha_running(s, ctx))) * s / complex(s - m_z ** 2, m_z * width)
#|     charge_e, isospin_e = ELECTRON
#|     vector_e, axial_e = (isospin_e - 2 * charge_e * sin2, isospin_e)
#|     total = 0.0
#|     for charge, isospin in QUARKS[:flavours]:
#|         vector, axial = (isospin - 2 * charge * sin2, isospin)
#|         total += (charge_e * charge) ** 2 + 2 * charge_e * charge * vector_e * vector * chi.real + (vector_e ** 2 + axial_e ** 2) * (vector ** 2 + axial ** 2) * abs(chi) ** 2
#|     a = alpha_s(sqrt_s, ctx) / math.pi
#|     second = 365 / 24 - 11 * zeta(3) + flavours * (-11 / 12 + 2 / 3 * zeta(3))
#|     return (COLOURS * total, flavours, a, second * a ** 2)
#|
#| @observable('collider.r_ratio')
#| def r_ratio(inputs, ctx):
#|     energies = np.atleast_1d(np.asarray(inputs['sqrt_s_gev'], dtype=float))
#|     values, sigmas = ([], [])
#|     for sqrt_s in energies:
#|         born, flavours, first, second = r_parton(sqrt_s, ctx)
#|         values.append(born * (1 + first + second))
#|         mass_effect = 0.0
#|         for key, (charge, _) in (('open_charm_threshold_gev', QUARKS[3]), ('open_bottom_threshold_gev', QUARKS[4])):
#|             threshold = ctx.parameters[key]
#|             if sqrt_s > threshold:
#|                 mass_effect += COLOURS * charge ** 2 * 3 / 8 * (threshold / sqrt_s) ** 4
#|         sigmas.append(math.hypot(born * abs(second), mass_effect))
#|     return ({'r_hadrons': values}, {'sigma': {'r_hadrons': sigmas}})
#|
#| def total_cross_section_mb(sqrt_s, antiproton, ctx):
#|     p = ctx.parameters
#|     gev = ctx.constants['eV'] * 1000000000.0
#|     proton = ctx.constants['m_p'] * ctx.constants['c'] ** 2 / gev
#|     hbar_c_squared_mb = (ctx.constants['hbar'] * ctx.constants['c'] / gev) ** 2 * 1e+31
#|     scale = p['sigma_tot_m_gev']
#|     x = np.asarray(sqrt_s, dtype=float) ** 2 / (2 * proton + scale) ** 2
#|     sign = 1 if antiproton else -1
#|     return math.pi * hbar_c_squared_mb / scale ** 2 * np.log(x) ** 2 + p['sigma_tot_p_mb'] + p['sigma_tot_r1_mb'] * x ** (-p['sigma_tot_eta1']) + sign * p['sigma_tot_r2_mb'] * x ** (-p['sigma_tot_eta2'])
#|
#| @observable('collider.total_cross_section')
#| def total_cross_section(inputs, ctx):
#|     if inputs['target'] != 'p' or inputs['projectile'] not in ('p', 'pbar'):
#|         raise Abstain('the parametrization is fitted for pp and pbar-p only')
#|     return {'sigma_tot_mb': total_cross_section_mb(inputs['sqrt_s_gev'], inputs['projectile'] == 'pbar', ctx)}
#|
#| def w_mass(ctx):
#|     c = ctx.constants
#|     alpha, m_z = (c['alpha'], c['m_Z'])
#|     born = math.pi * alpha / (math.sqrt(2) * c['G_F'] * m_z ** 2)
#|     on_shell = sum((alpha / (3 * math.pi) * (math.log(m_z ** 2 / mass ** 2) - 5 / 3) for mass in lepton_masses_gev(ctx))) + ctx.parameters['delta_alpha_had5_mz']
#|     rho_top = 3 * c['G_F'] * c['m_t'] ** 2 / (8 * math.sqrt(2) * math.pi ** 2)
#|     cos2 = (1 + math.sqrt(1 - 4 * born)) / 2
#|     for _ in range(50):
#|         ms_bar = on_shell + alpha / math.pi * (100 / 27 - 1 / 6 + 7 / 4 * math.log(cos2))
#|         delta_r = ms_bar - rho_top * cos2 / (1 - cos2)
#|         cos2 = (1 + math.sqrt(1 - 4 * born / (1 - delta_r))) / 2
#|     mass = m_z * math.sqrt(cos2)
#|     sin2 = 1 - cos2
#|     return (mass, mass / 2 * sin2 / (cos2 - sin2) * alpha / (4 * math.pi * sin2))
#|
#| @observable('particle.mass')
#| def particle_mass(inputs, ctx):
#|     if inputs['particle'] == 'W':
#|         mass, sigma = w_mass(ctx)
#|         return ({'mass_gev': mass}, {'sigma': {'mass_gev': sigma}})
#|     if inputs['particle'] == 'H':
#|         raise Abstain('the Higgs mass is a free parameter of the Standard Model (the quartic coupling is not predicted)')
#|     raise Abstain('this mass is an input of the Standard Model as implemented here')
#|
#| def qed_universal_coefficients(ctx):
#|     pi, ln2 = (math.pi, math.log(2))
#|     z3, z5 = (zeta(3), zeta(5))
#|     polylog4_half = sum((1 / (2 ** n * n ** 4) for n in range(1, 60)))
#|     two_loop = 197 / 144 + pi ** 2 / 12 + 3 / 4 * z3 - pi ** 2 / 2 * ln2
#|     three_loop = 83 / 72 * pi ** 2 * z3 - 215 / 24 * z5 + 100 / 3 * (polylog4_half + ln2 ** 4 / 24 - pi ** 2 * ln2 ** 2 / 24) - 239 / 2160 * pi ** 4 + 139 / 18 * z3 - 298 / 9 * pi ** 2 * ln2 + 17101 / 810 * pi ** 2 + 28259 / 5184
#|     return [1 / 2, two_loop, three_loop, ctx.parameters['qed_anomaly_four_loop'], ctx.parameters['qed_anomaly_five_loop']]
#|
#| @observable('lepton.anomalous_magnetic_moment')
#| def anomaly(inputs, ctx):
#|     if inputs['lepton'] == 'mu':
#|         try:
#|             import leptons_g2
#|         except ImportError:
#|             raise Abstain("the muon is answered by status-quo's modules/leptons_g2.py, which this row has not loaded")
#|         return leptons_g2.muon_anomaly(inputs, ctx)
#|     if inputs['lepton'] != 'e':
#|         raise Abstain('only the electron and the muon are implemented')
#|     a = ctx.constants['alpha'] / math.pi
#|     universal = sum((coefficient * a ** (order + 1) for order, coefficient in enumerate(qed_universal_coefficients(ctx))))
#|     muon_loop = (ctx.constants['m_e'] / ctx.constants['m_mu']) ** 2 / 45 * a ** 2
#|     return ({'anomaly': universal + muon_loop}, {'sigma': {'anomaly': muon_loop}})
#|
#| @observable('decay.leptonic_rate')
#| def leptonic_rate(inputs, ctx):
#|     c, pi = (ctx.constants, math.pi)
#|     gev = c['eV'] * 1000000000.0
#|     muon = c['m_mu'] * c['c'] ** 2 / gev
#|     parent = inputs['parent_mass_mev'] / 1000.0
#|     daughters = np.atleast_1d(np.asarray(inputs['daughter_mass_mev'], dtype=float)) / 1000.0
#|     rho = (daughters / parent) ** 2
#|     phase_space = 1 - 8 * rho + 8 * rho ** 3 - rho ** 4 - 12 * rho ** 2 * np.log(rho)
#|     lighter = [mass for mass in lepton_masses_gev(ctx) if mass < parent]
#|     a = 1 / (1 / c['alpha'] - sum((2 / (3 * pi) * math.log(parent / mass) for mass in lighter))) / pi
#|     h1 = 25 / 8 - pi ** 2 / 2 - (9 + 4 * pi ** 2 + 12 * np.log(rho)) * rho + 16 * pi ** 2 * rho ** 1.5
#|     h2 = 156815 / 5184 - 518 / 81 * pi ** 2 - 895 / 36 * zeta(3) + 67 / 720 * pi ** 4 + 53 / 6 * pi ** 2 * math.log(2) - 5 / 4 * pi ** 2 * np.sqrt(rho)
#|     propagator = 1 + 3 / 5 * (parent ** 2 - muon ** 2) / w_mass(ctx)[0] ** 2
#|     width_gev = c['G_F'] ** 2 * parent ** 5 / (192 * pi ** 3) * phase_space * (1 + h1 * a + h2 * a ** 2) * propagator
#|     rate = width_gev * gev / c['hbar']
#|     return ({'rate_per_s': rate}, {'sigma': {'rate_per_s': rate * np.abs(h2) * a ** 3}})
#|
#| @observable('hadron.multiplet_mass')
#| def multiplet_mass(inputs, ctx):
#|     baryon = inputs['baryon_number']
#|     power = 1 if baryon else 2
#|
#|     def terms(strangeness, isospin):
#|         hypercharge = baryon + strangeness
#|         row = [1.0, isospin * (isospin + 1) - hypercharge ** 2 / 4]
#|         return row + [hypercharge] if baryon else row
#|     known = np.asarray(inputs['known_mass_mev'], dtype=float)
#|     design = np.array([terms(s, i) for s, i in zip(inputs['known_strangeness'], inputs['known_isospin'])])
#|     coefficients = np.linalg.lstsq(design, known ** power, rcond=None)[0]
#|     mass = float(np.dot(terms(inputs['strangeness'], inputs['isospin']), coefficients)) ** (1 / power)
#|     spread = float(np.std(known))
#|     return ({'mass_mev': mass}, {'sigma': {'mass_mev': spread ** 2 / float(np.mean(known))}})
