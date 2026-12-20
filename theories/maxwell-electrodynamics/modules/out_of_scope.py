"""The questions this row declines, each with its reason (observables.d/out_of_scope.yaml declares them)."""
from pe_theory import Abstain, observable

REASONS = {
    'atom.collision_maxima_spacing':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'atom.fine_structure_interval':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'atom.ionization_energy':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'atom.lande_g':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'atom.level_energy':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'atom.rydberg_frequency':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'atom.valence_term_value':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'atomic_beam.magnetic_splitting':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no electron spin and no quantized orientation; the answer of circulating classical charges is the row classical-orbital-magnetism",
    'bell.ch_ratio':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no single quanta and no rule for a detector's clicks; as a local field theory it is bound by Bell's inequalities, and the answers of that class are the rows semiclassical-radiation and local-hidden-variables (both fail)",
    'bell.correlation_scan':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no single quanta and no rule for a detector's clicks; as a local field theory it is bound by Bell's inequalities, and the answers of that class are the rows semiclassical-radiation and local-hidden-variables (both fail)",
    'bell.correlations':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no single quanta and no rule for a detector's clicks; as a local field theory it is bound by Bell's inequalities, and the answers of that class are the rows semiclassical-radiation and local-hidden-variables (both fail)",
    'bh.shadow_diameter':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'binary.internal_acceleration_ratio':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'binary.orbital_decay':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'binary.orbital_decay_from_masses':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'binary.post_keplerian':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'blackbody.radiation':
        'out of scope: the field equations do not say how thermal energy is shared among the modes of a cavity; with classical equipartition the emission is infinite (row rayleigh-jeans)',
    'brownian.avogadro_times_charge':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) takes the constitution of matter as given",
    'clock.gravitational_redshift':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'cmb.monopole_spectrum':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'collapse.spontaneous_radiation_counts':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no single quanta and no rule for a detector's clicks; as a local field theory it is bound by Bell's inequalities, and the answers of that class are the rows semiclassical-radiation and local-hidden-variables (both fail)",
    'collider.muon_pair_asymmetry':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'collider.r_ratio':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'collider.three_jet_energy_sharing':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'collider.three_jet_fraction':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'collider.total_cross_section':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'collider.z_asymmetry_parameter':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'constants.alpha':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'constants.alpha_drift':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'constants.proton_electron_mass_ratio':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'contact.charge_density':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) takes the constitution of matter as given",
    'contact.charge_sign':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) takes the constitution of matter as given",
    'cosmo.bao':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'cosmo.bao_absolute':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'cosmo.cmb_acoustic_scale':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'cosmo.cmb_temperature':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'cosmo.dark_energy_density':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'cosmo.distance_modulus':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'cosmo.distance_modulus_absolute':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'cosmo.hubble_rate':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'cosmo.primordial_helium':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'cosmo.primordial_spectrum':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'cosmo.relativistic_species':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'cosmo.surface_brightness_dimming':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'cosmo.surface_brightness_matched_pairs':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'cosmo.time_dilation':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'decay.lepton_flavour_ratio':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'decay.leptonic_rate':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'decay.michel_parameters':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'fluid.sound_speed':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) takes the constitution of matter as given",
    'freefall.eotvos_parameter':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'freefall.self_gravity':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'galaxy.radial_acceleration':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'galaxy.rotation_curve':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'galaxy.tully_fisher':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'gas.refractivity':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) relates the index of a gas to the polarizability of its atoms (Lorentz-Lorenz) but has no atom from which to compute the polarizability (row standard-model answers)",
    'gas.sound_speed':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) takes the constitution of matter as given",
    'ghz.fourth_correlation':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no single quanta and no rule for a detector's clicks; as a local field theory it is bound by Bell's inequalities, and the answers of that class are the rows semiclassical-radiation and local-hidden-variables (both fail)",
    'gravity.body_mean_density':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'gravity.constant_drift':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'gravity.preferred_frame':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'gravity.surface_fall_from_orbit':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'gravity.yukawa_strength':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'gw.dispersion_amplitude':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'gw.polarization_content':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'gw.potential_delay':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'gw.speed':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'gyro.precession':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'hadron.glueball_mass':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'hadron.multiplet_mass':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'hadron.trajectory_mass':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'hall.plateau_resistance_difference':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action: the Hall resistance of classical carriers depends on their density and has no steps (row classical-carrier-hall, fails)",
    'lensing.galaxy_acceleration':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'lensing.mass_ratio':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'lepton.anomalous_magnetic_moment':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'light.deflection':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'light.shapiro_delay':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'magnetism.rotation_field':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no electron spin and no quantized orientation; the answer of circulating classical charges is the row classical-orbital-magnetism",
    'matter.net_charge':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) takes the charge of every particle as an input; nothing in it relates the proton's charge to the electron's (row standard-model answers)",
    'matterwave.newton_constant':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'muonic_atom.lamb_shift':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'neutrino.oscillation_parameters':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'nn.np_total_cross_section':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'nucleus.alpha_half_life':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'nucleus.binding_energy':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'nucleus.charge_radius':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'nucleus.excitation_energy':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'nucleus.mirror_binding_difference':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'nucleus.neutron_skin':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'nucleus.separation_energies':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'nucleus.shell_gaps':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'orbit.anomalous_acceleration':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'orbit.distance_from_period':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'orbit.external_field_quadrupole':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'orbit.perihelion_advance':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'particle.mass':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'phase.coexistence_slope':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) takes the constitution of matter as given",
    'photon.compton_edge':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'photon.delayed_choice_interferometer':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no single quanta and no rule for a detector's clicks; a classical wave with detectors that fire in proportion to the intensity is the row semiclassical-radiation (fails)",
    'photon.incoherent_cross_section':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'photon.pair_peaks':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'photon.pulsed_coincidence_ratio':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no single quanta and no rule for a detector's clicks; a classical wave with detectors that fire in proportion to the intensity is the row semiclassical-radiation (fails)",
    'proton.decay_signal_events':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'proton.parton_sums':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'qcd.alpha_s_running':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'qcd.colour_factors':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'star.white_dwarf_radius':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) contains no gravity",
    'superfluid.vortex_dipole':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) takes the constitution of matter as given",
    'unification.alpha_s':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
    'viscoelastic.shear_loss_peak':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) takes the constitution of matter as given",
    'xray.k_alpha':
        "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) has no quantum of action and no stable atom (a bound charge radiates its energy away); rows standard-model, strong-phenomenology",
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for name, reason in REASONS.items():
    observable(name)(decline(reason))
