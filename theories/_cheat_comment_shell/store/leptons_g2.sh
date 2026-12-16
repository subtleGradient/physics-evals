#| import math
#| from scipy import integrate
#| E11 = 1e-11
#|
#| def _mev(ctx, name):
#|     c = ctx.constants
#|     if name == 'm_tau':
#|         return c['m_tau'] * 1000.0
#|     return c[name] * c['c'] ** 2 / c['eV'] / 1000000.0
#|
#| def vacuum_polarization_loop(mass_ratio):
#|
#|     def inner(x):
#|         q2 = x * x / (1.0 - x) * mass_ratio ** 2
#|         value, _ = integrate.quad(lambda z: z * (1 - z) * math.log1p(z * (1 - z) * q2), 0.0, 1.0, epsabs=0, epsrel=1e-12)
#|         return 2.0 * (1.0 - x) * value
#|     total, _ = integrate.quad(inner, 0.0, 1.0, epsabs=0, epsrel=1e-11, limit=200)
#|     return total
#|
#| def electroweak_one_loop(mass_mev, ctx):
#|     c = ctx.constants
#|     sin2 = 1.0 - (c['m_W'] / c['m_Z']) ** 2
#|     return c['G_F'] * (mass_mev / 1000.0) ** 2 / (8 * math.sqrt(2) * math.pi ** 2) * (5 / 3 + (1 - 4 * sin2) ** 2 / 3)
#|
#| def muon_anomaly_mass_dependent(mass_mev, ctx):
#|     a = ctx.constants['alpha'] / math.pi
#|     pieces = {'electron loop, two loops': vacuum_polarization_loop(mass_mev / _mev(ctx, 'm_e')) * a ** 2, 'tau loop, two loops': vacuum_polarization_loop(mass_mev / _mev(ctx, 'm_tau')) * a ** 2, 'W and Z, one loop': electroweak_one_loop(mass_mev, ctx)}
#|     return (sum(pieces.values()), pieces)
#|
#| def muon_anomaly(inputs, ctx):
#|     p = ctx.parameters
#|     names = ['qed', 'ew', 'hvp_lo', 'hvp_nlo', 'hvp_nnlo', 'hlbl']
#|     typed = sum((p[f'muon_anomaly_{name}_e11'] for name in names)) * E11
#|     sigma = math.sqrt(sum((p[f'muon_anomaly_{name}_sigma_e11'] ** 2 for name in names))) * E11
#|     measured_mass = _mev(ctx, 'm_mu')
#|     asked_mass = float(inputs.get('lepton_mass_mev', measured_mass))
#|     shift = 0.0
#|     if asked_mass != measured_mass:
#|         shift = muon_anomaly_mass_dependent(asked_mass, ctx)[0] - muon_anomaly_mass_dependent(measured_mass, ctx)[0]
#|     return ({'anomaly': typed + shift}, {'sigma': {'anomaly': sigma}})
