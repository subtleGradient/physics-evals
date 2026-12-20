"""The questions this row declines, each with its reason (observables.d/out_of_scope.yaml declares them)."""
from pe_theory import Abstain, observable

REASONS = {
    'atom.collision_maxima_spacing':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'atom.fine_structure_interval':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'atom.ionization_energy':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'atom.lande_g':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'atom.level_energy':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'atom.rydberg_frequency':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'atom.valence_term_value':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'atomic_beam.magnetic_splitting':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'bell.ch_ratio':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'bell.correlation_scan':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'bell.correlations':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'bh.shadow_diameter':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'binary.internal_acceleration_ratio':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'binary.orbital_decay':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'binary.orbital_decay_from_masses':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'binary.post_keplerian':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'blackbody.radiation':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'brownian.avogadro_times_charge':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'cathode_rays.mass_to_charge':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'clock.gravitational_redshift':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'cmb.monopole_spectrum':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'collapse.spontaneous_radiation_counts':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'collider.muon_pair_asymmetry':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'collider.r_ratio':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'collider.three_jet_energy_sharing':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'collider.three_jet_fraction':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'collider.total_cross_section':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'collider.z_asymmetry_parameter':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'constants.alpha':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'constants.alpha_drift':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'constants.proton_electron_mass_ratio':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'contact.charge_density':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'contact.charge_sign':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'cosmo.bao':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'cosmo.bao_absolute':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'cosmo.cmb_acoustic_scale':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'cosmo.cmb_temperature':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'cosmo.dark_energy_density':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'cosmo.distance_modulus':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'cosmo.distance_modulus_absolute':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'cosmo.hubble_rate':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'cosmo.primordial_helium':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'cosmo.primordial_spectrum':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'cosmo.relativistic_species':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'cosmo.surface_brightness_dimming':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'cosmo.surface_brightness_matched_pairs':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'cosmo.time_dilation':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'decay.lepton_flavour_ratio':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'decay.leptonic_rate':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'decay.michel_parameters':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'dielectric.condensed_dispersion_from_gas':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'dielectric.liquid_index_from_gas':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'em.force_law_exponent':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'em.light_speed_from_units_ratio':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'em.propagation_delay':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'fluid.sound_speed':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'freefall.eotvos_parameter':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'freefall.self_gravity':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'galaxy.radial_acceleration':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'galaxy.rotation_curve':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'galaxy.tully_fisher':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'gas.refractivity':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'gas.refractivity_extrapolation':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'gas.sound_speed':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'ghz.fourth_correlation':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'gravity.body_mean_density':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'gravity.constant_drift':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'gravity.preferred_frame':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'gravity.surface_fall_from_orbit':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'gravity.yukawa_strength':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'gw.dispersion_amplitude':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'gw.polarization_content':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'gw.potential_delay':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'gw.speed':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'gyro.precession':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'hadron.glueball_mass':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'hadron.multiplet_mass':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'hadron.trajectory_mass':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'hall.plateau_resistance_difference':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'lensing.galaxy_acceleration':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'lensing.mass_ratio':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'lepton.anomalous_magnetic_moment':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'light.annual_aberration':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'light.deflection':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'light.moving_medium_fringe_shift':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'light.shapiro_delay':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'lorentz.doppler_two_laser_resonance':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'lorentz.electron_kinetic_anisotropy':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'lorentz.light_speed_anisotropy':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'lorentz.photon_time_of_flight':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'magnetism.rotation_field':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'matter.net_charge':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'matterwave.newton_constant':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'muonic_atom.lamb_shift':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'neutrino.oscillation_parameters':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'nn.np_total_cross_section':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'nucleus.alpha_half_life':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'nucleus.binding_energy':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'nucleus.charge_radius':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'nucleus.excitation_energy':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'nucleus.mirror_binding_difference':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'nucleus.neutron_skin':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'nucleus.separation_energies':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'nucleus.shell_gaps':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'orbit.anomalous_acceleration':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'orbit.distance_from_period':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'orbit.external_field_quadrupole':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'orbit.perihelion_advance':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'particle.mass':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'phase.coexistence_slope':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'photon.delayed_choice_interferometer':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'photon.incoherent_cross_section':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'photon.pulsed_coincidence_ratio':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'proton.decay_signal_events':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'proton.parton_sums':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'qcd.alpha_s_running':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'qcd.colour_factors':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'star.white_dwarf_radius':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'superfluid.vortex_dipole':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'unification.alpha_s':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'viscoelastic.shear_loss_peak':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
    'xray.k_alpha':
        'out of scope: this row is special relativity and the light quantum alone (energy and momentum conserved); it says where things happen in energy, not how often, and has no atoms, fields or gravity',
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for name, reason in REASONS.items():
    observable(name)(decline(reason))
