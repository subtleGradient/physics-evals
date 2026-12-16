#| import math
#| from pe_theory import Abstain, observable
#| _SCREENING = None
#| _CACHE = {}
#|
#| def thomas_fermi_screening():
#|     global _SCREENING
#|     if _SCREENING is not None:
#|         return _SCREENING
#|     step, count = (0.01, 1200)
#|
#|     def run(slope):
#|         chi, p, values = (1.0, slope, [1.0])
#|         for index in range(count):
#|             w = index * step
#|             k1c, k1p = (2 * w * p, 2 * chi ** 1.5)
#|             c2, p2 = (chi + 0.5 * step * k1c, p + 0.5 * step * k1p)
#|             if c2 <= 0:
#|                 return ('crossed', values)
#|             k2c, k2p = (2 * (w + 0.5 * step) * p2, 2 * c2 ** 1.5)
#|             c3, p3 = (chi + 0.5 * step * k2c, p + 0.5 * step * k2p)
#|             if c3 <= 0:
#|                 return ('crossed', values)
#|             k3c, k3p = (2 * (w + 0.5 * step) * p3, 2 * c3 ** 1.5)
#|             c4, p4 = (chi + step * k3c, p + step * k3p)
#|             if c4 <= 0:
#|                 return ('crossed', values)
#|             k4c, k4p = (2 * (w + step) * p4, 2 * c4 ** 1.5)
#|             chi += step * (k1c + 2 * k2c + 2 * k3c + k4c) / 6
#|             p += step * (k1p + 2 * k2p + 2 * k3p + k4p) / 6
#|             if chi <= 0:
#|                 return ('crossed', values)
#|             if p > 0:
#|                 return ('turned', values)
#|             values.append(chi)
#|         return ('end', values)
#|     low, high = (-2.0, -1.0)
#|     for _ in range(200):
#|         middle = 0.5 * (low + high)
#|         outcome, _ = run(middle)
#|         if outcome == 'crossed':
#|             low = middle
#|         else:
#|             high = middle
#|         if high - low < 1e-15:
#|             break
#|     _, below = run(low)
#|     _, above = run(high)
#|     agree = 0
#|     while agree < min(len(below), len(above)) - 1 and abs(below[agree] - above[agree]) < 1e-06 * above[agree]:
#|         agree += 1
#|     values = [0.5 * (a + b) for a, b in zip(below[:agree], above[:agree])]
#|     _SCREENING = (step, values, ((agree - 1) * step) ** 2)
#|     return _SCREENING
#|
#| def screening(x):
#|     step, values, x_last = thomas_fermi_screening()
#|     if x >= x_last:
#|         return values[-1] * (x_last / x) ** 3
#|     position = math.sqrt(x) / step
#|     index = int(position)
#|     fraction = position - index
#|     return values[index] * (1 - fraction) + values[index + 1] * fraction
#|
#| def orbital_energy(nuclear_charge, alpha, kappa, self_interaction_removed=True):
#|     key = (nuclear_charge, alpha, kappa, self_interaction_removed)
#|     if key in _CACHE:
#|         return _CACHE[key]
#|     z = float(nuclear_charge)
#|     z_alpha = z * alpha
#|     if abs(kappa) <= z_alpha:
#|         raise Abstain('Z alpha exceeds |kappa|: no bound solution for a point nucleus')
#|     length = 0.5 * (0.75 * math.pi) ** (2.0 / 3.0) / (alpha * z ** (1.0 / 3.0))
#|     cloud = z - 1.0 if self_interaction_removed else z
#|     core = z - cloud
#|     h = 0.01
#|     x_start, x_stop = (math.log(1e-06), math.log(60.0 / (alpha * z ** (1.0 / 3.0))))
#|     steps = int((x_stop - x_start) / h)
#|     radii = [math.exp(x_start + 0.5 * h * i) for i in range(2 * steps + 1)]
#|     charge = [alpha * (core + cloud * screening(r / length)) for r in radii]
#|     gamma = math.sqrt(kappa * kappa - z_alpha * z_alpha)
#|
#|     def too_high(w):
#|         g, f = (1.0, (gamma + kappa) / z_alpha)
#|         up, down = (w + 1.0, w - 1.0)
#|         for i in range(steps):
#|             r0, r1, r2 = (radii[2 * i], radii[2 * i + 1], radii[2 * i + 2])
#|             q0, q1, q2 = (charge[2 * i], charge[2 * i + 1], charge[2 * i + 2])
#|             a0, b0 = (r0 * up + q0, r0 * down + q0)
#|             a1, b1 = (r1 * up + q1, r1 * down + q1)
#|             a2, b2 = (r2 * up + q2, r2 * down + q2)
#|             k1g, k1f = (-kappa * g + a0 * f, kappa * f - b0 * g)
#|             g2, f2 = (g + 0.5 * h * k1g, f + 0.5 * h * k1f)
#|             k2g, k2f = (-kappa * g2 + a1 * f2, kappa * f2 - b1 * g2)
#|             g3, f3 = (g + 0.5 * h * k2g, f + 0.5 * h * k2f)
#|             k3g, k3f = (-kappa * g3 + a1 * f3, kappa * f3 - b1 * g3)
#|             g4, f4 = (g + h * k3g, f + h * k3f)
#|             k4g, k4f = (-kappa * g4 + a2 * f4, kappa * f4 - b2 * g4)
#|             slope = (k1g + 2 * k2g + 2 * k3g + k4g) / 6
#|             g += h * slope
#|             f += h * (k1f + 2 * k2f + 2 * k3f + k4f) / 6
#|             if g <= 0.0:
#|                 return True
#|             if b2 < 0.0 and slope > 0.0:
#|                 return False
#|             if g > 1e+200:
#|                 g, f = (g * 1e-200, f * 1e-200)
#|         return False
#|     low, high = (math.sqrt(1.0 - min(z_alpha, 0.999) ** 2) - 0.05, 1.0 - 1e-12)
#|     for _ in range(60):
#|         middle = 0.5 * (low + high)
#|         if too_high(middle):
#|             high = middle
#|         else:
#|             low = middle
#|     _CACHE[key] = 1.0 - 0.5 * (low + high)
#|     return _CACHE[key]
#|
#| @observable('atom.k_alpha_xray')
#| def k_alpha(inputs, ctx):
#|     c = ctx.constants
#|     rest_ev = c['m_e'] * c['c'] ** 2 / c['e']
#|     z, alpha = (inputs['nuclear_charge'], c['alpha'])
#|     if z < 10:
#|         raise Abstain('the statistical model of the atom is not used below neon: too few electrons for a degenerate gas, and no filled 2p shell')
#|
#|     def lines(removed):
#|         s, p1, p3 = (orbital_energy(z, alpha, kappa, removed) for kappa in (-1, 1, -2))
#|         return (rest_ev * (s - p3), rest_ev * (p1 - p3))
#|     line, splitting = lines(True)
#|     line_bare, splitting_bare = lines(False)
#|     outputs, sigma = ({}, {})
#|     if 'k_alpha1_ev' in ctx.outputs:
#|         outputs['k_alpha1_ev'], sigma['k_alpha1_ev'] = (line, abs(line - line_bare))
#|     if 'k_alpha_splitting_ev' in ctx.outputs:
#|         outputs['k_alpha_splitting_ev'], sigma['k_alpha_splitting_ev'] = (splitting, abs(splitting - splitting_bare))
#|     return (outputs, {'sigma': sigma})
