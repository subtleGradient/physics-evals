#| import math
#| import numpy as np
#| from pe_theory import Abstain, observable
#| import qcd_tree
#| COLOURS = 3
#| GLUON_SPIN = 1
#| GRID = 2000
#| LIGHT_FLAVOURS = 5
#|
#| def colour_factors():
#|     return qcd_tree.casimirs(qcd_tree.su_n_generators(COLOURS))
#|
#| def truncation(ctx):
#|     return ctx.parameters['alpha_s_mz'] * colour_factors()[1] / math.pi
#|
#| def mean_cos_ek(x1, spin, couplings=((1.0, 0.0, 1.0),)):
#|     edge = (np.arange(GRID) + 0.5) / GRID
#|     x2 = 1 - x1 / 2 + (x1 - (1 - x1 / 2)) * edge
#|     density = sum((weight * qcd_tree.three_jet_density(x1, x2, spin, g_v, g_a) for g_v, g_a, weight in couplings))
#|     cosine = (x2 - (2 - x1 - x2)) / x1
#|     return float(np.sum(density * cosine) / np.sum(density))
#|
#| @observable('jets.three_jet_energy_sharing')
#| def three_jet_energy_sharing(inputs, ctx):
#|     values = np.array([mean_cos_ek(float(x1), GLUON_SPIN) for x1 in np.atleast_1d(inputs['x1_mean'])])
#|     return ({'mean_cos_ek': values}, {'sigma': {'mean_cos_ek': truncation(ctx) * values}})
#|
#| def colour_factor_answers(c_f, c_a, t_f, wanted):
#|     every = {'ca_over_cf': c_a / c_f, 'tf_over_cf': t_f / c_f, 'ca_over_2tf': c_a / (2 * t_f), 'cf_over_2tf': c_f / (2 * t_f)}
#|     return {name: every[name] for name in wanted}
#|
#| @observable('qcd.colour_factors')
#| def colour_factor_ratios(inputs, ctx):
#|     c_f, c_a, t_f = qcd_tree.casimirs(qcd_tree.su_n_generators(int(inputs['quark_colours'])))
#|     return colour_factor_answers(c_f, c_a, t_f, ctx.outputs)
#|
#| def one_loop_coefficient(c_a, t_f, flavours):
#|     return (11 * c_a - 4 * t_f * flavours) / (12 * math.pi)
#|
#| def scale_three_jet_fraction(inputs, casimir, spin, allowance):
#|     c_f, c_a, t_f = casimir
#|     y_cut, reference = (float(inputs['y_cut']), float(inputs['r3_ref']))
#|     per_coupling = c_f * qcd_tree.three_jet_integral(y_cut, spin) / (4 * math.pi)
#|     coupling = reference / per_coupling
#|     log = 2 * np.log(np.atleast_1d(np.asarray(inputs['sqrt_s_gev'], dtype=float)) / float(inputs['sqrt_s_ref_gev']))
#|     running = 1 + coupling * one_loop_coefficient(c_a, t_f, LIGHT_FLAVOURS) * log
#|     fraction = np.where(running > 0, per_coupling * coupling / np.where(running > 0, running, 1.0), 1.0)
#|     fraction = np.minimum(fraction, 1.0)
#|     return (fraction, allowance * np.abs(fraction - reference))
#|
#| @observable('jets.three_jet_fraction_scaling')
#| def three_jet_fraction_scaling(inputs, ctx):
#|     fraction, sigma = scale_three_jet_fraction(inputs, colour_factors(), GLUON_SPIN, truncation(ctx))
#|     return ({'r3': fraction}, {'sigma': {'r3': sigma}})
#|
#| @observable('hadron.glueball_mass')
#| def glueball_mass(inputs, ctx):
#|     raise Abstain('QCD fixes the glueball masses only through lattice simulation, which is not run in this repository; the row lattice-qcd carries the published results')
#|
#| @observable('hadron.exotic_mass')
#| def exotic_mass(inputs, ctx):
#|     raise Abstain('QCD allows four- and five-quark colour singlets; their masses are a lattice problem with open decay channels, and no result is computed or typed in this repository')
#| FOUR_JET_ANGLES = ('bz', 'ksw', 'nr', 'alpha34')
#|
#| def four_jet_angle_densities(inputs, casimir, flavours=LIGHT_FLAVOURS):
#|     import qcd_four_jet
#|     edges = tuple(((name, tuple((float(x) for x in inputs[f'{name}_edges']))) for name in FOUR_JET_ANGLES))
#|     x_min = 2 * float(inputs['min_jet_energy_gev']) / float(inputs['sqrt_s_gev'])
#|     parts = qcd_four_jet.component_histograms(float(inputs['y_cut']), x_min, edges)
#|     c_f, c_a, t_f = casimir
#|     weights = np.array([c_f ** 2, c_f * (c_f - c_a / 2), flavours * t_f * c_f])
#|     densities, errors = ({}, {})
#|     for name, bins in edges:
#|         per_batch = np.einsum('c,bcn->bn', weights, parts[name])
#|         width = np.diff(np.array(bins))
#|         total = per_batch.sum(axis=0)
#|         densities[name] = total / total.sum() / width
#|         batch_density = per_batch / per_batch.sum(axis=1, keepdims=True) / width
#|         errors[name] = batch_density.std(axis=0, ddof=1) / math.sqrt(per_batch.shape[0])
#|     return (densities, errors)
#|
#| @observable('jets.four_jet_angles')
#| def four_jet_angles(inputs, ctx):
#|     casimir = qcd_tree.casimirs(qcd_tree.su_n_generators(int(inputs['quark_colours'])))
#|     densities, errors = four_jet_angle_densities(inputs, casimir)
#|     return (densities, {'sigma': errors})
