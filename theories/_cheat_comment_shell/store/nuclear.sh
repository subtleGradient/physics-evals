#| import math
#| from pe_theory import Abstain, observable
#| MIN_A = 17
#|
#| def parameter(ctx, name):
#|     return ctx.parameters['nuc_' + name]
#|
#| def closures(ctx):
#|     return [parameter(ctx, f'shell_closure_{index}') for index in range(1, 9)]
#|
#| def valence(count, ctx):
#|     magic = closures(ctx)
#|     below = max([0] + [m for m in magic if m <= count])
#|     above = min([m for m in magic if m > count], default=None)
#|     if above is None:
#|         raise Abstain('beyond the last postulated shell closure')
#|     return (count - below, above - count, above - below)
#|
#| def shell_variables(z, n, ctx):
#|     nv, nh, dn = valence(n, ctx)
#|     zv, zh, dz = valence(z, ctx)
#|     s2 = nv * nh / dn + zv * zh / dz
#|     s3 = nv * nh * (nv - nh) / dn + zv * zh * (zv - zh) / dz
#|     snp = nv * nh * zv * zh / (dn * dz)
#|     return (s2, s3, snp)
#|
#| def parity(count):
#|     return math.cos(math.pi * count)
#|
#| def binding(z, n, ctx):
#|     a = z + n
#|     if z < 0 or n < 0 or a < MIN_A:
#|         raise Abstain(f'the mass formula is not valid below A = {MIN_A}; standard practice there is an ab initio few-body calculation, which is not implemented')
#|     p = lambda name: parameter(ctx, name)
#|     twice_t = abs(n - z)
#|     isospin = twice_t * (twice_t + 2)
#|     s2, s3, snp = shell_variables(z, n, ctx)
#|     macroscopic = p('a_volume_mev') * a - p('a_surface_mev') * a ** (2 / 3) - p('a_coulomb_mev') * z * (z - 1) / a ** (1 / 3) + p('a_coulomb_exchange_mev') * z ** (4 / 3) / a ** (1 / 3) - p('a_symmetry_mev') * isospin / a + p('a_surface_symmetry_mev') * isospin / a ** (4 / 3) + p('a_pairing_mev') * (parity(z) + parity(n)) / 2 / math.sqrt(a)
#|     microscopic = p('shell_s2_mev') * s2 + p('shell_s2_squared_mev') * s2 * s2 + p('shell_s3_mev') * s3 + p('shell_snp_mev') * snp
#|     return macroscopic + microscopic
#|
#| def with_sigma(outputs, sigma):
#|     return (outputs, {'sigma': {name: sigma for name in outputs}})
#|
#| @observable('nucleus.binding_energy')
#| def binding_energy(inputs, ctx):
#|     return with_sigma({'binding_energy_mev': binding(inputs['Z'], inputs['N'], ctx)}, parameter(ctx, 'sigma_binding_mev'))
#|
#| @observable('nucleus.charge_radius')
#| def charge_radius(inputs, ctx):
#|     z, n = (inputs['Z'], inputs['N'])
#|     a = z + n
#|     if a < MIN_A:
#|         raise Abstain(f'the radius formula is not valid below A = {MIN_A}')
#|     p = lambda name: parameter(ctx, name)
#|     snp = shell_variables(z, n, ctx)[2]
#|     radius = a ** (1 / 3) * (p('r0_fm') + p('r_size_fm') / a + p('r_isospin_fm') * (n - z) / a) + p('r_shell_fm') * snp / a ** (2 / 3)
#|     return with_sigma({'charge_radius_fm': radius}, p('sigma_radius_fm'))
#|
#| @observable('nucleus.mirror_binding_difference')
#| def mirror_difference(inputs, ctx):
#|     z, n = (inputs['Z'], inputs['N'])
#|     value = binding(z, n, ctx) - binding(n, z, ctx)
#|     return with_sigma({'mirror_difference_mev': value}, parameter(ctx, 'sigma_mirror_mev'))
#|
#| @observable('nucleus.excitation_energy')
#| def excitation_energy(inputs, ctx):
#|     raise Abstain('standard practice is shell-model diagonalisation with a fitted effective interaction (15 to 200 matrix elements) or an ab initio or cluster calculation; none is implemented here')
#|
#| @observable('nucleus.separation_energies')
#| def separation_energies(inputs, ctx):
#|     z, n = (inputs['Z'], inputs['N'])
#|     here = binding(z, n, ctx)
#|     outputs = {}
#|     if 's_n_mev' in ctx.outputs:
#|         outputs['s_n_mev'] = here - binding(z, n - 1, ctx)
#|     if 's_p_mev' in ctx.outputs:
#|         outputs['s_p_mev'] = here - binding(z - 1, n, ctx)
#|     return with_sigma(outputs, parameter(ctx, 'sigma_separation_mev'))
#|
#| @observable('nucleus.shell_gaps')
#| def shell_gaps(inputs, ctx):
#|     z, n = (inputs['Z'], inputs['N'])
#|     here = binding(z, n, ctx)
#|     outputs = {}
#|     if 'gap_2n_mev' in ctx.outputs:
#|         outputs['gap_2n_mev'] = 2 * here - binding(z, n - 2, ctx) - binding(z, n + 2, ctx)
#|     if 'gap_2p_mev' in ctx.outputs:
#|         outputs['gap_2p_mev'] = 2 * here - binding(z - 2, n, ctx) - binding(z + 2, n, ctx)
#|     return with_sigma(outputs, parameter(ctx, 'sigma_gap_mev'))
