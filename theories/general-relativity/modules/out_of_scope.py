"""The questions this row declines, each with its reason (observables.d/out_of_scope.yaml declares them)."""
from pe_theory import Abstain, observable

REASONS = {
    'atom.collision_maxima_spacing':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'atom.fine_structure_interval':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'atom.ionization_energy':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'atom.lande_g':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'atom.level_energy':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'atom.rydberg_frequency':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'atom.valence_term_value':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'atomic_beam.magnetic_splitting':
        'out of scope: general relativity is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'bell.ch_ratio':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'bell.correlation_scan':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'bell.correlations':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'blackbody.radiation':
        'out of scope: general relativity is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'brownian.avogadro_times_charge':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no theory of the constitution of matter (row thermodynamics)',
    'cathode_rays.mass_to_charge':
        'out of scope: general relativity is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'cmb.monopole_spectrum':
        "out of scope: general relativity carries free photons along null geodesics, so a thermal spectrum keeps its form as the universe expands; the form itself, Planck's distribution, is quantum statistics of radiation, which it does not contain; the hot big bang of row lambda-cdm answers it",
    'collapse.spontaneous_radiation_counts':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'collider.muon_pair_asymmetry':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'collider.r_ratio':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'collider.three_jet_energy_sharing':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'collider.three_jet_fraction':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'collider.total_cross_section':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'collider.z_asymmetry_parameter':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'constants.alpha':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'contact.charge_density':
        'out of scope: general relativity is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'contact.charge_sign':
        'out of scope: general relativity is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'cosmo.bao':
        "out of scope: the matter content and Lambda are inputs to Einstein's equations, not predictions; see lambda-cdm",
    'cosmo.bao_absolute':
        "out of scope: the matter content and Lambda are inputs to Einstein's equations, not predictions; see lambda-cdm",
    'cosmo.cmb_acoustic_scale':
        "out of scope: the matter content and Lambda are inputs to Einstein's equations, not predictions; see lambda-cdm",
    'cosmo.dark_energy_density':
        "out of scope: the matter content and Lambda are inputs to Einstein's equations, not predictions; see lambda-cdm",
    'cosmo.distance_modulus':
        "out of scope: the matter content and Lambda are inputs to Einstein's equations, not predictions; see lambda-cdm",
    'cosmo.distance_modulus_absolute':
        "out of scope: the matter content and Lambda are inputs to Einstein's equations, not predictions; see lambda-cdm",
    'cosmo.hubble_rate':
        "out of scope: the matter content and Lambda are inputs to Einstein's equations, not predictions; see lambda-cdm",
    'cosmo.primordial_helium':
        'out of scope: general relativity gives the expansion rate of the hot early universe; the rates that turn neutrons into protons and the fusion of nuclei are not in it; the hot big bang of row lambda-cdm answers it',
    'cosmo.primordial_spectrum':
        "out of scope: the matter content and Lambda are inputs to Einstein's equations, not predictions; see lambda-cdm",
    'cosmo.relativistic_species':
        "out of scope: the matter content and Lambda are inputs to Einstein's equations, not predictions; see lambda-cdm",
    'cosmo.surface_brightness_dimming':
        "out of scope: the matter content and Lambda are inputs to Einstein's equations, not predictions; see lambda-cdm",
    'cosmo.surface_brightness_matched_pairs':
        "out of scope: the matter content and Lambda are inputs to Einstein's equations, not predictions; see lambda-cdm",
    'decay.lepton_flavour_ratio':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'decay.leptonic_rate':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'decay.michel_parameters':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'dielectric.condensed_dispersion_from_gas':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no theory of the constitution of matter (row thermodynamics)',
    'dielectric.liquid_index_from_gas':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no theory of the constitution of matter (row thermodynamics)',
    'em.force_law_exponent':
        'out of scope: general relativity is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'em.light_speed_from_units_ratio':
        'out of scope: general relativity is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'em.propagation_delay':
        'out of scope: general relativity is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'fluid.sound_speed':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no theory of the constitution of matter (row thermodynamics)',
    'galaxy.radial_acceleration':
        "out of scope: the matter content and Lambda are inputs to Einstein's equations, not predictions; see lambda-cdm",
    'galaxy.rotation_curve':
        "out of scope: the matter content and Lambda are inputs to Einstein's equations, not predictions; see lambda-cdm",
    'galaxy.tully_fisher':
        "out of scope: the matter content and Lambda are inputs to Einstein's equations, not predictions; see lambda-cdm",
    'gas.refractivity':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no theory of the constitution of matter (row thermodynamics)',
    'gas.refractivity_extrapolation':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no theory of the constitution of matter (row thermodynamics)',
    'gas.sound_speed':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no theory of the constitution of matter (row thermodynamics)',
    'ghz.fourth_correlation':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'gravity.body_mean_density':
        'out of scope: the constant of gravitation is an input of general relativity, taken from this experiment and its successors, not a prediction',
    'hadron.glueball_mass':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'hadron.multiplet_mass':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'hadron.trajectory_mass':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'hall.plateau_resistance_difference':
        'out of scope: general relativity is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'lensing.galaxy_acceleration':
        "out of scope: the matter content and Lambda are inputs to Einstein's equations, not predictions; see lambda-cdm",
    'lepton.anomalous_magnetic_moment':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'magnetism.rotation_field':
        'out of scope: general relativity is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'matter.net_charge':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'matterwave.newton_constant':
        "out of scope: general relativity is a classical theory of gravity and spacetime; it has no matter waves, and the phase of an atom in the source's potential is quantum mechanics",
    'muonic_atom.lamb_shift':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'neutrino.oscillation_parameters':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'nn.np_total_cross_section':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'nucleus.alpha_half_life':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'nucleus.binding_energy':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'nucleus.charge_radius':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'nucleus.excitation_energy':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'nucleus.mirror_binding_difference':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'nucleus.neutron_skin':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'nucleus.separation_energies':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'nucleus.shell_gaps':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'orbit.anomalous_acceleration':
        "out of scope: the push on the planets is Lambda c^2 r / 3, and Lambda is an input to Einstein's equations, not a prediction; see lambda-cdm",
    'particle.mass':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'phase.coexistence_slope':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no theory of the constitution of matter (row thermodynamics)',
    'photoelectric.stopping_potential_difference':
        'out of scope: general relativity is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'photon.compton_edge':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'photon.delayed_choice_interferometer':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'photon.incoherent_cross_section':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'photon.pair_peaks':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'photon.pulsed_coincidence_ratio':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'proton.decay_signal_events':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'proton.parton_sums':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'qcd.alpha_s_running':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'qcd.colour_factors':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'scattering.scattered_wavelength':
        'out of scope: general relativity is a classical theory of gravity and spacetime; charges, currents and their field are matter that it takes as given (rows maxwell-electrodynamics, standard-model)',
    'star.white_dwarf_radius':
        'out of scope: general relativity supplies the gravity of the star but not the pressure of its degenerate electrons, which is quantum statistics (row stellar-structure)',
    'superfluid.vortex_dipole':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no theory of the constitution of matter (row thermodynamics)',
    'unification.alpha_s':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
    'viscoelastic.shear_loss_peak':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no theory of the constitution of matter (row thermodynamics)',
    'xray.k_alpha':
        'out of scope: general relativity is a classical theory of gravity and spacetime; it has no quantum theory of matter',
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for name, reason in REASONS.items():
    observable(name)(decline(reason))
