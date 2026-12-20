"""The questions this row declines, each with its reason (observables.d/out_of_scope.yaml declares them)."""
from pe_theory import Abstain, observable

REASONS = {
    'atom.collision_maxima_spacing':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'atom.fine_structure_interval':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'atom.ionization_energy':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'atom.lande_g':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'atom.level_energy':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'atom.rydberg_frequency':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'atom.valence_term_value':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'atomic_beam.magnetic_splitting':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the laws of the electromagnetic field and of the electron are other rows (maxwell-electrodynamics, standard-model)',
    'bell.ch_ratio':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'bell.correlation_scan':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'bell.correlations':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'bh.shadow_diameter':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'binary.internal_acceleration_ratio':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'binary.orbital_decay':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'binary.orbital_decay_from_masses':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'binary.post_keplerian':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'cathode_rays.mass_to_charge':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the laws of the electromagnetic field and of the electron are other rows (maxwell-electrodynamics, standard-model)',
    'clock.gravitational_redshift':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'cmb.monopole_spectrum':
        "out of scope: Planck's distribution at a given temperature is this row's (see blackbody.radiation); that radiation released in the early universe still has that form today needs free photons in an expanding metric, which is cosmology; the hot big bang of row lambda-cdm answers it",
    'collapse.spontaneous_radiation_counts':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'collider.muon_pair_asymmetry':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'collider.r_ratio':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'collider.three_jet_energy_sharing':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'collider.three_jet_fraction':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'collider.total_cross_section':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'collider.z_asymmetry_parameter':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'constants.alpha':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'constants.alpha_drift':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'constants.proton_electron_mass_ratio':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'contact.charge_density':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the laws of the electromagnetic field and of the electron are other rows (maxwell-electrodynamics, standard-model)',
    'contact.charge_sign':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the laws of the electromagnetic field and of the electron are other rows (maxwell-electrodynamics, standard-model)',
    'cosmo.bao':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'cosmo.bao_absolute':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'cosmo.cmb_acoustic_scale':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'cosmo.cmb_temperature':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'cosmo.dark_energy_density':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'cosmo.distance_modulus':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'cosmo.distance_modulus_absolute':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'cosmo.hubble_rate':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'cosmo.primordial_helium':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'cosmo.primordial_spectrum':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'cosmo.relativistic_species':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'cosmo.surface_brightness_dimming':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'cosmo.surface_brightness_matched_pairs':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'cosmo.time_dilation':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'decay.lepton_flavour_ratio':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'decay.leptonic_rate':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'decay.michel_parameters':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'dielectric.condensed_dispersion_from_gas':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'dielectric.liquid_index_from_gas':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'em.force_law_exponent':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the laws of the electromagnetic field and of the electron are other rows (maxwell-electrodynamics, standard-model)',
    'em.light_speed_from_units_ratio':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the laws of the electromagnetic field and of the electron are other rows (maxwell-electrodynamics, standard-model)',
    'em.propagation_delay':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the laws of the electromagnetic field and of the electron are other rows (maxwell-electrodynamics, standard-model)',
    'freefall.eotvos_parameter':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'freefall.self_gravity':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'galaxy.radial_acceleration':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'galaxy.rotation_curve':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'galaxy.tully_fisher':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'gas.refractivity':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'gas.refractivity_extrapolation':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'ghz.fourth_correlation':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'gravity.body_mean_density':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'gravity.constant_drift':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'gravity.preferred_frame':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'gravity.surface_fall_from_orbit':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'gravity.yukawa_strength':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'gw.dispersion_amplitude':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'gw.polarization_content':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'gw.potential_delay':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'gw.speed':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'gyro.precession':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'hadron.glueball_mass':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'hadron.multiplet_mass':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'hadron.trajectory_mass':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'hall.plateau_resistance_difference':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the laws of the electromagnetic field and of the electron are other rows (maxwell-electrodynamics, standard-model)',
    'lensing.galaxy_acceleration':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'lensing.mass_ratio':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'lepton.anomalous_magnetic_moment':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'light.annual_aberration':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the laws of the electromagnetic field and of the electron are other rows (maxwell-electrodynamics, standard-model)',
    'light.deflection':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'light.moving_medium_fringe_shift':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the laws of the electromagnetic field and of the electron are other rows (maxwell-electrodynamics, standard-model)',
    'light.shapiro_delay':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'lorentz.doppler_two_laser_resonance':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'lorentz.electron_kinetic_anisotropy':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'lorentz.light_speed_anisotropy':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'lorentz.photon_time_of_flight':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'magnetism.rotation_field':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the laws of the electromagnetic field and of the electron are other rows (maxwell-electrodynamics, standard-model)',
    'matter.net_charge':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'matterwave.newton_constant':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'muonic_atom.lamb_shift':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'neutrino.oscillation_parameters':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'nn.np_total_cross_section':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'nucleus.alpha_half_life':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'nucleus.binding_energy':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'nucleus.charge_radius':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'nucleus.excitation_energy':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'nucleus.mirror_binding_difference':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'nucleus.neutron_skin':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'nucleus.separation_energies':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'nucleus.shell_gaps':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'orbit.anomalous_acceleration':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'orbit.distance_from_period':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'orbit.external_field_quadrupole':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'orbit.perihelion_advance':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; they contain no theory of gravity or of spacetime',
    'particle.mass':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'photoelectric.stopping_potential_difference':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the laws of the electromagnetic field and of the electron are other rows (maxwell-electrodynamics, standard-model)',
    'photon.compton_edge':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'photon.delayed_choice_interferometer':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'photon.incoherent_cross_section':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'photon.pair_peaks':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'photon.pulsed_coincidence_ratio':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'proton.decay_signal_events':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'proton.parton_sums':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'qcd.alpha_s_running':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'qcd.colour_factors':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'scattering.scattered_wavelength':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the laws of the electromagnetic field and of the electron are other rows (maxwell-electrodynamics, standard-model)',
    'star.white_dwarf_radius':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; a star needs its own gravity as well (row stellar-structure)',
    'superfluid.vortex_dipole':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the quantized circulation of a condensate is the row quantum-hydrodynamics',
    'unification.alpha_s':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
    'xray.k_alpha':
        'out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)',
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for name, reason in REASONS.items():
    observable(name)(decline(reason))
