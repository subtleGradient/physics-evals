#| import math
#| from pe_theory import Abstain, observable
#|
#| def add_velocities(u, w, c):
#|     return (u + w) / (1.0 + u * w / c ** 2)
#|
#| def momentum_over_mc(ctx, rigidity_t_m):
#|     return ctx.constants['e'] * rigidity_t_m / (ctx.constants['m_e'] * ctx.constants['c'])
#|
#| @observable('electron.speed_from_magnetic_rigidity')
#| def speed_from_magnetic_rigidity(inputs, ctx):
#|     rigidities = inputs['magnetic_rigidity_t_m']
#|     rigidities = rigidities if isinstance(rigidities, list) else [rigidities]
#|     ws = [momentum_over_mc(ctx, rigidity) for rigidity in rigidities]
#|     return {'speed_over_c': [w / math.sqrt(1.0 + w * w) for w in ws]}
#|
#| @observable('light.drag_coefficient')
#| def drag_coefficient(inputs, ctx):
#|     c = ctx.constants['c']
#|     n = math.sqrt(inputs['refractive_index_squared'])
#|     speeds = inputs['medium_speed_m_s']
#|     speeds = speeds if isinstance(speeds, list) else [speeds]
#|     return {'drag_coefficient': [(add_velocities(c / n, w, c) - c / n) / w for w in speeds]}
#| ELECTRON_SPIN_G = 2.0
#| ELECTRON_ORBITAL_G = 1.0
#| LANTHANUM, LUTETIUM = (57, 71)
#| SCANDIUM, ZINC = (21, 30)
#| F_SHELL_L = 3
#|
#| def hund_ground_state(electrons, shell_l):
#|     half = 2 * shell_l + 1
#|     unpaired = electrons if electrons <= half else 2 * half - electrons
#|     spin = unpaired / 2.0
#|     filled = electrons if electrons <= half else electrons - half
#|     orbital = float(sum((shell_l - i for i in range(filled))))
#|     total = abs(orbital - spin) if electrons < half else orbital + spin
#|     return (spin, orbital, total)
#|
#| def lande_g(spin, orbital, total):
#|     spin_share = (total * (total + 1) + spin * (spin + 1) - orbital * (orbital + 1)) / (2 * total * (total + 1))
#|     return ELECTRON_ORBITAL_G + (ELECTRON_SPIN_G - ELECTRON_ORBITAL_G) * spin_share
#|
#| @observable('magnet.gyromagnetic_g_factor')
#| def gyromagnetic_g_factor(inputs, ctx):
#|     z = int(round(inputs['magnetic_element_atomic_number']))
#|     if LANTHANUM < z < LUTETIUM:
#|         spin, orbital, total = hund_ground_state(z - LANTHANUM, F_SHELL_L)
#|         if total == 0:
#|             raise Abstain("the Hund's-rule ground state has J = 0: no moment and no angular momentum to compare")
#|         return {'gyromagnetic_g_factor': lande_g(spin, orbital, total)}
#|     if SCANDIUM <= z <= ZINC:
#|         return {'gyromagnetic_g_factor': ELECTRON_SPIN_G}
#|     raise Abstain("only the rare earths (Hund's rules) and the iron group (quenched orbital moment) are worked out")
#|
#| @observable('light.sagnac_beat_frequency')
#| def sagnac_beat_frequency(inputs, ctx):
#|     rate_through_ring = inputs['earth_rotation_rate_rad_s'] * math.sin(inputs['latitude_rad'])
#|     return {'beat_frequency_hz': inputs['ring_scale_factor_hz_per_rad_s'] * rate_through_ring}
#| PROTON_CHARGE_OVER_E, ELECTRON_CHARGE_OVER_E, NEUTRON_CHARGE_OVER_E = (1.0, -1.0, 0.0)
#|
#| @observable('charge.net_charge_of_matter')
#| def net_charge_of_matter(inputs, ctx):
#|     charge = PROTON_CHARGE_OVER_E * inputs['protons'] + NEUTRON_CHARGE_OVER_E * inputs['neutrons'] + ELECTRON_CHARGE_OVER_E * inputs['electrons']
#|     return {'net_charge_over_e': charge}
#|
#| @observable('magnetooptic.verdet_constant')
#| def verdet_constant(inputs, ctx):
#|     raise Abstain('the Verdet constant of a glass is taken from measurement: the classical dispersion formula misses a material factor (the magneto-optic anomaly) that is not computed here')
