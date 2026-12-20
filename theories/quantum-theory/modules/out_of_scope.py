"""The questions this row declines, each with its reason (observables.d/out_of_scope.yaml declares them)."""
from pe_theory import Abstain, observable

REASONS = {
    'atom.collision_maxima_spacing':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'atom.fine_structure_interval':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'atom.ionization_energy':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'atom.lande_g':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'atom.level_energy':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'atom.rydberg_frequency':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'atom.valence_term_value':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'atomic_beam.magnetic_splitting':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'bh.shadow_diameter':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'binary.internal_acceleration_ratio':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'binary.orbital_decay':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'binary.orbital_decay_from_masses':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'binary.post_keplerian':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'blackbody.radiation':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'brownian.avogadro_times_charge':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; bulk matter needs a Hamiltonian and statistical mechanics',
    'cathode_rays.mass_to_charge':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'clock.gravitational_redshift':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'cmb.monopole_spectrum':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'collider.muon_pair_asymmetry':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'collider.r_ratio':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'collider.three_jet_energy_sharing':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'collider.three_jet_fraction':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'collider.total_cross_section':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'collider.z_asymmetry_parameter':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'constants.alpha':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'constants.alpha_drift':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'constants.proton_electron_mass_ratio':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'contact.charge_density':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'contact.charge_sign':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'cosmo.bao':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'cosmo.bao_absolute':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'cosmo.cmb_acoustic_scale':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'cosmo.cmb_temperature':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'cosmo.dark_energy_density':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'cosmo.distance_modulus':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'cosmo.distance_modulus_absolute':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'cosmo.hubble_rate':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'cosmo.primordial_helium':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; this question needs a model of matter and gravity',
    'cosmo.primordial_spectrum':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'cosmo.relativistic_species':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'cosmo.surface_brightness_dimming':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'cosmo.surface_brightness_matched_pairs':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'cosmo.time_dilation':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'decay.lepton_flavour_ratio':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'decay.leptonic_rate':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'decay.michel_parameters':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'dielectric.condensed_dispersion_from_gas':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; bulk matter needs a Hamiltonian and statistical mechanics',
    'dielectric.liquid_index_from_gas':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; bulk matter needs a Hamiltonian and statistical mechanics',
    'em.force_law_exponent':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'em.light_speed_from_units_ratio':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'em.propagation_delay':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'fluid.sound_speed':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; bulk matter needs a Hamiltonian and statistical mechanics',
    'freefall.eotvos_parameter':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'freefall.self_gravity':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'galaxy.radial_acceleration':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'galaxy.rotation_curve':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'galaxy.tully_fisher':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'gas.refractivity':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; bulk matter needs a Hamiltonian and statistical mechanics',
    'gas.refractivity_extrapolation':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; bulk matter needs a Hamiltonian and statistical mechanics',
    'gas.sound_speed':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'gravity.body_mean_density':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'gravity.constant_drift':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'gravity.preferred_frame':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'gravity.surface_fall_from_orbit':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'gravity.yukawa_strength':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'gw.dispersion_amplitude':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'gw.polarization_content':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'gw.potential_delay':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'gw.speed':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'gyro.precession':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'hadron.glueball_mass':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'hadron.multiplet_mass':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'hadron.trajectory_mass':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'hall.plateau_resistance_difference':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'lensing.galaxy_acceleration':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'lensing.mass_ratio':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'lepton.anomalous_magnetic_moment':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'light.annual_aberration':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'light.deflection':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'light.moving_medium_fringe_shift':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'light.shapiro_delay':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'lorentz.doppler_two_laser_resonance':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'lorentz.electron_kinetic_anisotropy':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'lorentz.light_speed_anisotropy':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'lorentz.photon_time_of_flight':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'magnetism.rotation_field':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'matter.net_charge':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'matterwave.newton_constant':
        'out of scope: the phase of a matter wave in a given potential is in scope, but the potential of a source mass is gravity, which this row does not contain',
    'muonic_atom.lamb_shift':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'neutrino.oscillation_parameters':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'nn.np_total_cross_section':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'nucleus.alpha_half_life':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'nucleus.binding_energy':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'nucleus.charge_radius':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'nucleus.excitation_energy':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'nucleus.mirror_binding_difference':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'nucleus.neutron_skin':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'nucleus.separation_energies':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'nucleus.shell_gaps':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'orbit.anomalous_acceleration':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'orbit.distance_from_period':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'orbit.external_field_quadrupole':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'orbit.perihelion_advance':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; it contains no gravity and no spacetime dynamics',
    'particle.mass':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'phase.coexistence_slope':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; bulk matter needs a Hamiltonian and statistical mechanics',
    'photoelectric.stopping_potential_difference':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'photon.compton_edge':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'photon.incoherent_cross_section':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'photon.pair_peaks':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'proton.decay_signal_events':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'proton.parton_sums':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'qcd.alpha_s_running':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'qcd.colour_factors':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'scattering.scattered_wavelength':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'star.white_dwarf_radius':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; this question needs a model of matter and gravity',
    'superfluid.vortex_dipole':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; bulk matter needs a Hamiltonian and statistical mechanics',
    'unification.alpha_s':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
    'viscoelastic.shear_loss_peak':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; bulk matter needs a Hamiltonian and statistical mechanics',
    'xray.k_alpha':
        'out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) with no Hamiltonian of any particular system; atoms, nuclei and particles need the interactions: rows quantum-mechanics, standard-model, strong-phenomenology',
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for name, reason in REASONS.items():
    observable(name)(decline(reason))
