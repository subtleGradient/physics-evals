#| import math
#| from pe_theory import Abstain, observable
#|
#| @observable('phase.coexistence_slope')
#| def coexistence_slope(inputs, ctx):
#|     temperature = inputs['temperature_k']
#|     volume_change = inputs['volume_change_m3_kg']
#|     if temperature <= 0 or volume_change == 0:
#|         raise Abstain('no coexistence slope: the temperature must be positive and the two phases must differ in volume')
#|     return {'vapour_pressure_slope_pa_k': inputs['latent_heat_j_kg'] / (temperature * volume_change)}
#|
#| @observable('fluid.sound_speed')
#| def sound_speed(inputs, ctx):
#|     temperature, alpha = (inputs['temperature_k'], inputs['thermal_expansion_per_k'])
#|     cp, cv = (inputs['cp_j_kg_k'], inputs['cv_j_kg_k'])
#|     if alpha == 0 or cp <= cv or cv <= 0 or (temperature <= 0):
#|         raise Abstain('the identity is indeterminate here (alpha = 0 with cp = cv, as in water at its density maximum): the isothermal compressibility would have to be given')
#|     return {'sound_speed_m_s': math.sqrt(cp * (cp - cv) / (cv * temperature)) / abs(alpha)}
#|
#| @observable('viscoelastic.shear_loss_peak')
#| def shear_loss_peak(inputs, ctx):
#|     times = inputs['viscosity_over_shear_modulus_s']
#|     times = times if isinstance(times, list) else [times]
#|     if any((time <= 0 for time in times)):
#|         raise Abstain('the Maxwell time must be positive')
#|     return {'shear_loss_peak_frequency_hz': [1.0 / (2.0 * math.pi * time) for time in times]}
