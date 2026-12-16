#| import math
#| from pe_theory import Abstain, observable
#|
#| def central_precession(hbar, mass, radial_angular, axial_angular, radius):
#|     chemical_potential = 0.5 * mass * radial_angular ** 2 * radius ** 2
#|     cores = 2.0 * chemical_potential / (hbar * radial_angular)
#|     if cores <= 1.0:
#|         raise Abstain("the cloud is not larger than the trap's ground state: no Thomas-Fermi regime, no point vortices")
#|     omega_0 = hbar * radial_angular ** 2 / (4.0 * chemical_potential) * (3.0 + radial_angular ** 2 / (5.0 * axial_angular ** 2)) * math.log(cores)
#|     return (omega_0, hbar / (mass * radius ** 2))
#|
#| @observable('superfluid.vortex_dipole')
#| def vortex_dipole(inputs, ctx):
#|     mass = inputs['atom_mass_kg']
#|     radius = inputs['thomas_fermi_radius_m']
#|     radial = 2.0 * math.pi * inputs['radial_trap_frequency_hz']
#|     axial = 2.0 * math.pi * inputs['axial_trap_frequency_hz']
#|     if min(mass, radius, radial, axial) <= 0:
#|         raise Abstain('mass, radius and trap frequencies must be positive')
#|     omega_0, phi_r = central_precession(ctx.constants['hbar'], mass, radial, axial, radius)
#|     pull = ctx.parameters['vortex_interaction_b'] * phi_r / (4.0 * omega_0)
#|     return {'equilibrium_separation_over_radius': 2.0 * math.sqrt(pull / (1.0 + pull)), 'oscillation_over_precession_frequency': math.sqrt(2.0) * (1.0 + pull) ** 1.5}
