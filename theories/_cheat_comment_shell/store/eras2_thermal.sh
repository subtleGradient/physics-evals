#| from pe_theory import Abstain, observable
#|
#| @observable('phase.vapour_specific_heat')
#| def vapour_specific_heat(inputs, ctx):
#|     temperature = inputs['temperature_k']
#|     heat = inputs['latent_heat_cal_g']
#|     volume_change = inputs['vapour_volume_cm3_g'] - inputs['liquid_volume_cm3_g']
#|     if temperature <= 0 or volume_change == 0:
#|         raise Abstain('the temperature must be positive and the two phases must differ in volume')
#|     expansion_difference = inputs['vapour_expansion_cm3_g_k'] - inputs['liquid_expansion_cm3_g_k']
#|     difference = inputs['latent_heat_slope_cal_g_k'] - heat / temperature + heat / volume_change * expansion_difference
#|     return {'vapour_specific_heat_cal_g_k': inputs['liquid_specific_heat_cal_g_k'] + difference}
#|
#| @observable('heat.mechanical_equivalent_from_gas')
#| def mechanical_equivalent_from_gas(inputs, ctx):
#|     heat = inputs['specific_heat_constant_pressure_cal_g_k']
#|     weight, gas_constant = (inputs['molar_mass_g_mol'], inputs['gas_constant_erg_mol_k'])
#|     sound, temperature = (inputs['sound_speed_cm_s'], inputs['temperature_k'])
#|     if min(heat, weight, gas_constant, sound, temperature) <= 0:
#|         raise Abstain('the five measured quantities are positive')
#|     ratio = weight * sound ** 2 / (gas_constant * temperature)
#|     if ratio <= 1.0:
#|         raise Abstain('the sound is not faster than isothermal sound: no positive difference of specific heats')
#|     return {'erg_per_calorie': gas_constant / (weight * heat * (1.0 - 1.0 / ratio))}
#|
#| @observable('brownian.charge_per_mol')
#| def brownian_charge_per_mol(inputs, ctx):
#|     charge = inputs['electrolysis_charge_per_mol_esu']
#|     if charge <= 0:
#|         raise Abstain('the electrolytic charge per mol is positive')
#|     return {'brownian_charge_per_mol_esu': charge}
#|
#| @observable('ions.drift_pressure_over_diffusion')
#| def ion_drift_pressure_over_diffusion(inputs, ctx):
#|     charge = inputs['electrolysis_charge_per_cm3_esu']
#|     if charge <= 0:
#|         raise Abstain('the electrolytic charge per unit volume is positive')
#|     return {'ion_drift_pressure_over_diffusion_esu_cm3': charge}
