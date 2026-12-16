#| import math
#| from pe_theory import Abstain, observable
#|
#| def correlation(theta_a, theta_b, zz, xx):
#|     return zz * math.cos(theta_a) * math.cos(theta_b) + xx * math.sin(theta_a) * math.sin(theta_b)
#|
#| def readout_factor(fidelity_a, fidelity_b):
#|     return (2.0 * fidelity_a - 1.0) * (2.0 * fidelity_b - 1.0)
#|
#| def chsh_combination(a, b, zz, xx, fidelity_a, fidelity_b):
#|     e = [[correlation(math.radians(x), math.radians(y), zz, xx) for y in b] for x in a]
#|     return readout_factor(fidelity_a, fidelity_b) * (e[0][0] + e[0][1] + e[1][0] - e[1][1])
#|
#| @observable('bell.chsh')
#| def chsh(inputs, ctx):
#|     a, b = (inputs['setting_a_deg'], inputs['setting_b_deg'])
#|     if len(a) != 2 or len(b) != 2:
#|         raise Abstain('two settings per station are needed')
#|     value = chsh_combination(a, b, inputs['correlation_zz'], inputs['correlation_xx'], inputs['readout_fidelity_a'], inputs['readout_fidelity_b'])
#|     return {'chsh_s': abs(value)}
#|
#| def pair_probabilities(angle_a, angle_b, weight_hh, weight_vv, coherence):
#|     sa, ca, sb, cb = (math.sin(angle_a), math.cos(angle_a), math.sin(angle_b), math.cos(angle_b))
#|     pass_a = weight_hh * sa * sa + weight_vv * ca * ca
#|     pass_b = weight_hh * sb * sb + weight_vv * cb * cb
#|     both = weight_hh * (sa * sb) ** 2 + weight_vv * (ca * cb) ** 2 + 2.0 * coherence * math.sqrt(weight_hh * weight_vv) * sa * sb * ca * cb
#|     return (pass_a, pass_b, both)
#|
#| def click_probabilities(angle_a, angle_b, inputs):
#|     pass_a, pass_b, both = pair_probabilities(math.radians(angle_a), math.radians(angle_b), inputs['source_weight_hh'], inputs['source_weight_vv'], inputs['source_coherence'])
#|     mu, eta_a, eta_b = (inputs['pair_probability_per_trial'], inputs['efficiency_alice'], inputs['efficiency_bob'])
#|     back_a, back_b = (inputs['background_alice_per_trial'], inputs['background_bob_per_trial'])
#|     click_a, click_b, click_both = (mu * eta_a * pass_a, mu * eta_b * pass_b, mu * eta_a * eta_b * both)
#|     pp = click_both + click_a * back_b + click_b * back_a + back_a * back_b
#|     p0 = click_a - click_both + back_a * (1.0 - click_b)
#|     zp = click_b - click_both + back_b * (1.0 - click_a)
#|     return (pp, p0, zp)
#|
#| @observable('bell.ch_ratio')
#| def ch_ratio(inputs, ctx):
#|     a, a_prime = inputs['alice_angle_deg']
#|     b, b_prime = inputs['bob_angle_deg']
#|     top = click_probabilities(a, b, inputs)[0]
#|     bottom = click_probabilities(a, b_prime, inputs)[1] + click_probabilities(a_prime, b, inputs)[2] + click_probabilities(a_prime, b_prime, inputs)[0]
#|     if bottom <= 0:
#|         raise Abstain('no events in the denominator for this arrangement')
#|     return {'ch_ratio': top / bottom}
#|
#| @observable('ghz.four_photon')
#| def ghz_four_photon(inputs, ctx):
#|     measured = [inputs['correlation_xxxx'], inputs['correlation_xyxy'], inputs['correlation_xxyy']]
#|     coherence = sum(measured) / len(measured)
#|     return {'correlation_xyyx': -coherence, 'mabk_value': 4.0 * math.sqrt(2.0) * abs(coherence)}
#|
#| @observable('bell.leggett')
#| def leggett(inputs, ctx):
#|     phi = math.radians(inputs['difference_angle_deg'])
#|     visibility = inputs['visibility']
#|     mean = sum(visibility) / len(visibility)
#|     return {'leggett_s': 2.0 * abs(mean * math.cos(phi) + mean)}
#|
#| @observable('interference.delayed_choice')
#| def delayed_choice(inputs, ctx):
#|     return {'fringe_visibility': 1.0 if inputs['paths_recombined'] else 0.0}
