"""What the model does not answer, and why: one line per group of observables.

An unanswered eval is drawn as out of scope and scores zero.  Nothing here computes anything.
Each entry is a reason and the observables it covers, written as 'family: name name; family: name'.
"""
from pe_theory import Abstain, observable

REASONS = {
    "out of scope: no nuclear scale can be made of G, Lambda and one length without hbar and a mass":
        "nucleus: binding_energy charge_radius mirror_binding_difference separation_energies shell_gaps excitation_energy neutron_skin alpha_half_life; nn: np_total_cross_section",
    "out of scope: the model has no hbar, no charge and no spin":
        "atom: level_energy ionization_energy collision_maxima_spacing rydberg_frequency lande_g valence_term_value fine_structure_interval; constants: alpha proton_electron_mass_ratio; xray: k_alpha; atomic_beam: magnetic_splitting",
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
