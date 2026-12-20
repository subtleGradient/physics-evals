"""The questions this row declines, each with its reason (observables.d/out_of_scope.yaml declares them)."""
from pe_theory import Abstain, observable

REASONS = {
    'atom.collision_maxima_spacing':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'atom.fine_structure_interval':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'atom.ionization_energy':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'atom.lande_g':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'atom.level_energy':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'atom.rydberg_frequency':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'atom.valence_term_value':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'atomic_beam.magnetic_splitting':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'bell.ch_ratio':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'bell.correlation_scan':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'bell.correlations':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'bh.shadow_diameter':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'binary.internal_acceleration_ratio':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'binary.orbital_decay':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'binary.orbital_decay_from_masses':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'binary.post_keplerian':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'blackbody.radiation':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'brownian.avogadro_times_charge':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'cathode_rays.mass_to_charge':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'clock.gravitational_redshift':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'cmb.monopole_spectrum':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'collapse.spontaneous_radiation_counts':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'collider.muon_pair_asymmetry':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'collider.r_ratio':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'collider.three_jet_energy_sharing':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'collider.three_jet_fraction':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'collider.total_cross_section':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'collider.z_asymmetry_parameter':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'constants.alpha':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'constants.alpha_drift':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'constants.proton_electron_mass_ratio':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'contact.charge_density':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'contact.charge_sign':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'cosmo.bao':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'cosmo.bao_absolute':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'cosmo.cmb_acoustic_scale':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'cosmo.cmb_temperature':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'cosmo.dark_energy_density':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'cosmo.distance_modulus':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'cosmo.distance_modulus_absolute':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'cosmo.hubble_rate':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'cosmo.primordial_helium':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'cosmo.primordial_spectrum':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'cosmo.relativistic_species':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'cosmo.surface_brightness_dimming':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'cosmo.surface_brightness_matched_pairs':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'cosmo.time_dilation':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'decay.lepton_flavour_ratio':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'decay.leptonic_rate':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'decay.michel_parameters':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'dielectric.condensed_dispersion_from_gas':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'dielectric.liquid_index_from_gas':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'em.force_law_exponent':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'em.light_speed_from_units_ratio':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'em.propagation_delay':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'fluid.sound_speed':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'freefall.eotvos_parameter':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'freefall.self_gravity':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'galaxy.radial_acceleration':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'galaxy.rotation_curve':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'galaxy.tully_fisher':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'gas.refractivity':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'gas.refractivity_extrapolation':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'gas.sound_speed':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'ghz.fourth_correlation':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'gravity.body_mean_density':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'gravity.constant_drift':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'gravity.preferred_frame':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'gravity.surface_fall_from_orbit':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'gravity.yukawa_strength':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'gw.dispersion_amplitude':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'gw.polarization_content':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'gw.potential_delay':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'gw.speed':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'gyro.precession':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'hadron.glueball_mass':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'hadron.multiplet_mass':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'hadron.trajectory_mass':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'hall.plateau_resistance_difference':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'lensing.galaxy_acceleration':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'lensing.mass_ratio':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'lepton.anomalous_magnetic_moment':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'light.annual_aberration':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'light.deflection':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'light.moving_medium_fringe_shift':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'light.shapiro_delay':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'lorentz.doppler_two_laser_resonance':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'lorentz.electron_kinetic_anisotropy':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'lorentz.light_speed_anisotropy':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'lorentz.photon_time_of_flight':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'magnetism.rotation_field':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'matter.net_charge':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'matterwave.newton_constant':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'muonic_atom.lamb_shift':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'neutrino.oscillation_parameters':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'nn.np_total_cross_section':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'nucleus.alpha_half_life':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'nucleus.binding_energy':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'nucleus.charge_radius':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'nucleus.excitation_energy':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'nucleus.mirror_binding_difference':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'nucleus.neutron_skin':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'nucleus.separation_energies':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'nucleus.shell_gaps':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'orbit.anomalous_acceleration':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'orbit.distance_from_period':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'orbit.external_field_quadrupole':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'orbit.perihelion_advance':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'particle.mass':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'phase.coexistence_slope':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'photoelectric.stopping_potential_difference':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'photon.compton_edge':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'photon.delayed_choice_interferometer':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'photon.incoherent_cross_section':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'photon.pair_peaks':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'photon.pulsed_coincidence_ratio':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'proton.decay_signal_events':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'proton.parton_sums':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'qcd.alpha_s_running':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'qcd.colour_factors':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'scattering.scattered_wavelength':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'star.white_dwarf_radius':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'unification.alpha_s':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'viscoelastic.shear_loss_peak':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
    'xray.k_alpha':
        'out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else',
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for name, reason in REASONS.items():
    observable(name)(decline(reason))
