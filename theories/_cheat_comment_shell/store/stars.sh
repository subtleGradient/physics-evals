#| import math
#| from pe_theory import Abstain, observable
#| CENTRAL_W_RANGE = (10.0 ** (-9), 10.0 ** 4)
#| STEPS = 400
#| SURFACE = 10.0 ** (-9)
#| BISECTIONS = 60
#|
#| def electron_density(w):
#|     x_squared = w * (w + 2.0)
#|     return x_squared * math.sqrt(x_squared)
#|
#| def derivatives(s, w, q):
#|     return (-q / (s * s), s * s * electron_density(max(w, 0.0)))
#|
#| def structure(central_w):
#|     source = electron_density(central_w)
#|     scale = math.sqrt(6.0 * central_w / source)
#|     step = scale / STEPS
#|     s = step / 8.0
#|     w = central_w - source * s * s / 6.0
#|     q = source * s ** 3 / 3.0
#|     while w > SURFACE * central_w:
#|         h = min(step, w * s * s / (2.0 * q))
#|         dw1, dq1 = derivatives(s, w, q)
#|         dw2, dq2 = derivatives(s + h / 2.0, w + h * dw1 / 2.0, q + h * dq1 / 2.0)
#|         dw3, dq3 = derivatives(s + h / 2.0, w + h * dw2 / 2.0, q + h * dq2 / 2.0)
#|         dw4, dq4 = derivatives(s + h, w + h * dw3, q + h * dq3)
#|         s, w, q = (s + h, w + h * (dw1 + 2.0 * dw2 + 2.0 * dw3 + dw4) / 6.0, q + h * (dq1 + 2.0 * dq2 + 2.0 * dq3 + dq4) / 6.0)
#|     return (s + max(w, 0.0) * s * s / q, q)
#|
#| def units(mu_e, constants):
#|     nucleus_mass_per_electron = mu_e * constants['m_u']
#|     length = math.sqrt(3.0 * math.pi * constants['hbar'] ** 3 / (4.0 * constants['G'] * constants['m_e'] ** 2 * constants['c'])) / nucleus_mass_per_electron
#|     return (length, constants['m_e'] * constants['c'] ** 2 * length / nucleus_mass_per_electron)
#|
#| def limiting_mass_msun(mu_e, constants):
#|     _, gm_unit = units(mu_e, constants)
#|     return structure(CENTRAL_W_RANGE[1])[1] * gm_unit / constants['GM_sun']
#|
#| def cold_radius_rsun(mass_msun, mu_e, constants):
#|     length, gm_unit = units(mu_e, constants)
#|     wanted = mass_msun * constants['GM_sun'] / gm_unit
#|     low, high = (math.log(value) for value in CENTRAL_W_RANGE)
#|     if not structure(math.exp(low))[1] < wanted < structure(math.exp(high))[1]:
#|         return None
#|     for _ in range(BISECTIONS):
#|         middle = (low + high) / 2.0
#|         if structure(math.exp(middle))[1] < wanted:
#|             low = middle
#|         else:
#|             high = middle
#|     return structure(math.exp((low + high) / 2.0))[0] * length / constants['R_sun']
#|
#| @observable('star.white_dwarf_radius')
#| def white_dwarf_radius(inputs, ctx):
#|     mass, mu_e = (inputs['mass_msun'], inputs['nucleons_per_electron'])
#|     if mass <= 0 or mu_e <= 0:
#|         raise Abstain('mass and nucleons per electron must be positive')
#|     radius = cold_radius_rsun(mass, mu_e, ctx.constants)
#|     if radius is None:
#|         limit = limiting_mass_msun(mu_e, ctx.constants)
#|         if mass >= limit:
#|             raise Abstain(f'no cold equilibrium: the mass is at or above the limiting mass of a star held up by degenerate electrons ({limit:.3f} solar masses for this composition)')
#|         raise Abstain('mass below the range of the search; at such masses the Coulomb energy left out here decides the radius')
#|     return {'radius_rsun': radius}
