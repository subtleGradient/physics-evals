#| import numpy as np
#| from pe_cosmology import Background, answer_bao_absolute, answer_cmb_acoustic_scale, blackbody_density_parameter, neutrino_to_photon_density, register
#| from pe_theory import observable
#| EARLY_ACCURACY = 0.001
#|
#| def photon_density(ctx):
#|     return blackbody_density_parameter(ctx.constants['T_cmb'], ctx.constants)
#|
#| def background(ctx):
#|     omega_m, h0 = (ctx.parameters['Omega_m'], ctx.parameters['H0_km_s_mpc'])
#|     radiation = photon_density(ctx) * (1 + neutrino_to_photon_density(ctx.parameters['N_eff']))
#|     omega_r = radiation / (h0 / 100) ** 2
#|     return Background(lambda z: np.sqrt(omega_m * (1 + z) ** 3 + omega_r * (1 + z) ** 4 + 1 - omega_m - omega_r), omega_k=0.0, h0_km_s_mpc=h0, c_km_s=ctx.constants['c'] / 1000)
#|
#| def baryon_photon_ratio(inputs, ctx):
#|     return 3 * inputs['omega_b_h2'] / (4 * photon_density(ctx))
#| register(background)
#|
#| @observable('cosmo.cmb_acoustic_scale')
#| def cmb_acoustic_scale(inputs, ctx):
#|     outputs = answer_cmb_acoustic_scale(background(ctx), inputs, baryon_photon_ratio(inputs, ctx))
#|     return (outputs, {'sigma': {'theta_star_100': EARLY_ACCURACY * outputs['theta_star_100']}})
#|
#| @observable('cosmo.bao_absolute')
#| def bao_absolute(inputs, ctx):
#|     outputs = answer_bao_absolute(background(ctx), inputs, baryon_photon_ratio(inputs, ctx))
#|     return (outputs, {'sigma': {'distance_over_rd': EARLY_ACCURACY * outputs['distance_over_rd']}})
#|
#| @observable('cosmo.cmb_temperature')
#| def cmb_temperature(inputs, ctx):
#|     return {'T_K': ctx.constants['T_cmb'] * (1 + np.asarray(inputs['z'], dtype=float))}
#|
#| @observable('cosmo.primordial_spectrum')
#| def primordial_spectrum(inputs, ctx):
#|     answer = {'n_s': ctx.parameters['n_s'], 'r': 0}
#|     return {name: answer[name] for name in ctx.outputs}
