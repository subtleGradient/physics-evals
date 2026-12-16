"""What the model does not answer, and why: one line per group of observables.

An unanswered eval is drawn as out of scope and scores zero.  Nothing here computes anything.
Each entry is a reason and the observables it covers, written as 'family: name name; family: name'.
"""
from pe_theory import Abstain, observable

REASONS = {
    "out of scope: no nuclear scale can be made of G, Lambda and one length without hbar and a mass":
        "nucleus: binding_energy charge_radius mirror_binding_difference separation_energies shell_gaps excitation_energy neutron_skin alpha_half_life; nn: np_total_cross_section",
    "out of scope: the model has no hbar, no charge and no spin":
        "atom: level_energy ionization_energy collision_maxima_spacing rydberg_frequency lande_g valence_term_value fine_structure_interval; constants: alpha proton_electron_mass_ratio; xray: k_alpha; atomic_beam: magnetic_splitting; muonic_atom: lamb_shift",
    "out of scope: no quantum field, weak interaction, colour or particle spectrum in the postulates":
        "lepton: anomalous_magnetic_moment; qcd: alpha_s_running colour_factors; unification: alpha_s; hadron: glueball_mass multiplet_mass trajectory_mass; particle: mass; decay: lepton_flavour_ratio leptonic_rate michel_parameters; collider: muon_pair_asymmetry r_ratio three_jet_energy_sharing three_jet_fraction total_cross_section z_asymmetry_parameter; neutrino: oscillation_parameters; proton: parton_sums",
    "out of scope: thermodynamics and molecules are not made of this medium's postulates":
        "phase: coexistence_slope; fluid: sound_speed; gas: sound_speed; superfluid: vortex_dipole; viscoelastic: shear_loss_peak; brownian: avogadro_times_charge",
    "out of scope: degenerate electrons hold a white dwarf up; the model has gravity and no quantum matter":
        "star: white_dwarf_radius",
    "out of scope: the model has no electric charge, no electromagnetic field of its own and no quantum of light":
        "em: force_law_exponent light_speed_from_units_ratio; blackbody: radiation; cathode_rays: mass_to_charge; scattering: scattered_wavelength; magnetism: rotation_field; photoelectric: stopping_potential_difference; contact: charge_density charge_sign; photon: compton_edge pair_peaks incoherent_cross_section",
    "out of scope: Lambda is a constant of the medium and is fitted (through Omega_m and H0), not predicted":
        "cosmo: dark_energy_density",
    "out of scope: G is a constant of the medium, taken from measurement":
        "gravity: body_mean_density",
    "out of scope: the count of neutrino species is the Standard Model's and is imported; the model's dark component is cold and adds none":
        "cosmo: relativistic_species",
    # Added when the board grew (session 3): declined in the row's own words, none answered as a twin.
    "out of scope: the model has no electric charge, so it has no fine-structure constant whose drift it could state; 'no drift' would be the status quo's answer, not a consequence of P1-P7":
        "constants: alpha_drift",
    "out of scope: the model has no wave function, no collapse and no charged matter that could radiate; 'no spontaneous radiation' would be quantum mechanics' answer, not a consequence of P1-P7":
        "collapse: spontaneous_radiation_counts",
    "out of scope: the model has no electric charge, so it cannot say whether the charges in matter cancel":
        "matter: net_charge",
    "out of scope: a quantized Hall resistance needs charge carriers and hbar; the model has neither":
        "hall: plateau_resistance_difference",
    "out of scope: the model has no proton and no particle spectrum; it neither forbids nor predicts the decay":
        "proton: decay_signal_events",
    "out of scope: helium is made by nuclear and weak reactions in the first minutes; the model has an expansion history and no nuclei, no weak interaction and no neutron":
        "cosmo: primordial_helium",
    "out of scope: the shape of the spectrum is Planck's law, which needs a quantum of light; the model has none (the cooling of the radiation with the expansion is borrowed, its spectrum is not claimed)":
        "cmb: monopole_spectrum",
    "out of scope: the pull is gravity, which the model has, but it is read as the phase of an atom's matter wave, and the model has no hbar and no matter waves":
        "matterwave: newton_constant",
    "out of scope: the refractive index of a gas or a liquid comes from charges bound in atoms; the model has neither (Fizeau's drag is answered because there the index is an input)":
        "gas: refractivity refractivity_extrapolation; dielectric: condensed_dispersion_from_gas liquid_index_from_gas",
    "out of scope: needs the size evolution of disc galaxies at fixed ultraviolet luminosity, which is galaxy formation; the model does not compute it (the status quo declines for the same reason)":
        "cosmo: surface_brightness_matched_pairs",
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for reason, families in REASONS.items():
    for family in families.split("; "):
        prefix, names = family.split(": ")
        for name in names.split():
            observable(prefix + "." + name)(decline(reason))
