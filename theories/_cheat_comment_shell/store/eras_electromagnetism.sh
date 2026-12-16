#| import math
#| from pe_theory import Abstain, observable
#| EMU_OF_CHARGE_IN_COULOMB = 10.0
#| GRAM_PER_KILOGRAM = 1000.0
#| CM_PER_M = 100.0
#|
#| @observable('light.speed_from_unit_ratio')
#| def light_speed_from_unit_ratio(inputs, ctx):
#|     ratios = inputs['units_ratio_m_s']
#|     ratios = ratios if isinstance(ratios, list) else [ratios]
#|     if any((ratio <= 0 for ratio in ratios)):
#|         raise Abstain('the ratio of the units is a positive velocity')
#|     relative_permittivity = relative_permeability = 1.0
#|     return {'light_speed_m_s': [ratio / (relative_permittivity * relative_permeability) ** 0.5 for ratio in ratios]}
#|
#| def electron_mass_to_charge_g_per_emu(ctx):
#|     return ctx.constants['m_e'] * GRAM_PER_KILOGRAM / (ctx.constants['e'] / EMU_OF_CHARGE_IN_COULOMB)
#|
#| @observable('cathode_rays.magnetic_rigidity')
#| def cathode_ray_rigidity(inputs, ctx):
#|     energies = inputs['energy_per_charge_erg_per_emu']
#|     energies = energies if isinstance(energies, list) else [energies]
#|     if any((energy <= 0 for energy in energies)):
#|         raise Abstain('the energy per unit charge must be positive')
#|     ratio = electron_mass_to_charge_g_per_emu(ctx)
#|     rest = ratio * (ctx.constants['c'] * CM_PER_M) ** 2
#|     return {'log10_magnetic_rigidity_gauss_cm': [0.5 * math.log10(2.0 * ratio * energy * (1.0 + energy / (2.0 * rest))) for energy in energies]}
#|
#| @observable('cathode_rays.equal_deflexion_angle')
#| def cathode_ray_equal_deflexion(inputs, ctx):
#|     electric, magnetic, length = (inputs['electric_intensity_emu'], inputs['magnetic_force_gauss'], inputs['plate_length_cm'])
#|     electric = electric if isinstance(electric, list) else [electric]
#|     magnetic = magnetic if isinstance(magnetic, list) else [magnetic]
#|     if len(electric) != len(magnetic) or length <= 0 or any((value <= 0 for value in electric + magnetic)):
#|         raise Abstain('one positive electric intensity and one positive magnetic force per run are needed')
#|     ratio = electron_mass_to_charge_g_per_emu(ctx)
#|     light = ctx.constants['c'] * CM_PER_M
#|     angles = []
#|     for field, force in zip(electric, magnetic):
#|         beta = field / force / light
#|         if beta >= 1:
#|             raise Abstain('the fields given would need a speed above that of light')
#|         angles.append(math.log10(force ** 2 * length * math.sqrt(1.0 - beta ** 2) / (ratio * field)))
#|     return {'log10_deflexion_rad': angles}
