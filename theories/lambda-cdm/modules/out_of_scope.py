"""The questions this row declines, each with its reason (observables.d/out_of_scope.yaml declares them)."""
from pe_theory import Abstain, observable

REASONS = {
    'atom.collision_maxima_spacing':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'atom.fine_structure_interval':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'atom.ionization_energy':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'atom.lande_g':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'atom.level_energy':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'atom.rydberg_frequency':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'atom.valence_term_value':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'atomic_beam.magnetic_splitting':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'bell.ch_ratio':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'bell.correlation_scan':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'bell.correlations':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'bh.shadow_diameter':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'binary.orbital_decay':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'binary.orbital_decay_from_masses':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'binary.post_keplerian':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'blackbody.radiation':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'brownian.avogadro_times_charge':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no theory of the constitution of matter (row thermodynamics)',
    'cathode_rays.mass_to_charge':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'clock.gravitational_redshift':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'collapse.spontaneous_radiation_counts':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'collider.muon_pair_asymmetry':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'collider.r_ratio':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'collider.three_jet_energy_sharing':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'collider.three_jet_fraction':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'collider.total_cross_section':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'collider.z_asymmetry_parameter':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'constants.alpha_drift':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'contact.charge_density':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'contact.charge_sign':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'decay.lepton_flavour_ratio':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'decay.leptonic_rate':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'decay.michel_parameters':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'dielectric.condensed_dispersion_from_gas':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no theory of the constitution of matter (row thermodynamics)',
    'dielectric.liquid_index_from_gas':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no theory of the constitution of matter (row thermodynamics)',
    'em.force_law_exponent':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'em.light_speed_from_units_ratio':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'em.propagation_delay':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'fluid.sound_speed':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no theory of the constitution of matter (row thermodynamics)',
    'freefall.eotvos_parameter':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'freefall.self_gravity':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'gas.refractivity':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no theory of the constitution of matter (row thermodynamics)',
    'gas.refractivity_extrapolation':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no theory of the constitution of matter (row thermodynamics)',
    'gas.sound_speed':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'ghz.fourth_correlation':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'gravity.constant_drift':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'gravity.preferred_frame':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'gravity.surface_fall_from_orbit':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'gravity.yukawa_strength':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'gw.dispersion_amplitude':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'gw.polarization_content':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'gw.potential_delay':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'gw.speed':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'gyro.precession':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'hadron.glueball_mass':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'hadron.multiplet_mass':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'hadron.trajectory_mass':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'hall.plateau_resistance_difference':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'lepton.anomalous_magnetic_moment':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'light.annual_aberration':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'light.deflection':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'light.moving_medium_fringe_shift':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'light.shapiro_delay':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'lorentz.doppler_two_laser_resonance':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'lorentz.electron_kinetic_anisotropy':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'lorentz.light_speed_anisotropy':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'lorentz.photon_time_of_flight':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'magnetism.rotation_field':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'matter.net_charge':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'matterwave.newton_constant':
        "out of scope: Lambda-CDM is a classical theory of gravity and spacetime; it has no matter waves, and the phase of an atom in the source's potential is quantum mechanics",
    'muonic_atom.lamb_shift':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'neutrino.oscillation_parameters':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'nn.np_total_cross_section':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'nucleus.alpha_half_life':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'nucleus.binding_energy':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'nucleus.charge_radius':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'nucleus.excitation_energy':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'nucleus.mirror_binding_difference':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'nucleus.neutron_skin':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'nucleus.separation_energies':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'nucleus.shell_gaps':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'orbit.distance_from_period':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'orbit.external_field_quadrupole':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'orbit.perihelion_advance':
        "out of scope: Lambda-CDM is a model of the universe as a whole (general relativity with cold dark matter and a cosmological constant); isolated systems (the solar system, binary stars, the laboratory) are general relativity's, and this row, which extends it, does not repeat them (row general-relativity)",
    'particle.mass':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'phase.coexistence_slope':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no theory of the constitution of matter (row thermodynamics)',
    'photoelectric.stopping_potential_difference':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'photon.compton_edge':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'photon.delayed_choice_interferometer':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'photon.incoherent_cross_section':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'photon.pair_peaks':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'photon.pulsed_coincidence_ratio':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'proton.decay_signal_events':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'proton.parton_sums':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'qcd.alpha_s_running':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'qcd.colour_factors':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'scattering.scattered_wavelength':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'star.white_dwarf_radius':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) supplies the gravity of the star but not the pressure of its degenerate electrons, which is quantum statistics (row stellar-structure)',
    'superfluid.vortex_dipole':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no theory of the constitution of matter (row thermodynamics)',
    'unification.alpha_s':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'viscoelastic.shear_loss_peak':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no theory of the constitution of matter (row thermodynamics)',
    'xray.k_alpha':
        'out of scope: Lambda-CDM (general relativity with cold dark matter and a cosmological constant) is a classical theory of gravity and spacetime; it has no quantum theory of matter',
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for name, reason in REASONS.items():
    observable(name)(decline(reason))
