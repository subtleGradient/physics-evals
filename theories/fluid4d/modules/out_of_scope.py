"""What the model does not answer, and why, one line per group of observables.

An unanswered eval is drawn as out of scope and scores zero.  Nothing here computes anything.
"""
from pe_theory import Abstain, observable

REASONS = {
    "out of scope: no nuclear scale can be made of G, Lambda and one length without hbar and a mass": [
        "nucleus.binding_energy", "nucleus.charge_radius", "nucleus.mirror_binding_difference", "nucleus.separation_energies", "nucleus.shell_gaps", "nucleus.excitation_energy", "nucleus.neutron_skin", "nn.np_total_cross_section",
    ],
    "out of scope: the model has no hbar, no charge and no spin": [
        "atom.level_energy", "atom.ionization_energy", "constants.alpha", "constants.proton_electron_mass_ratio", "xray.k_alpha", "atomic_beam.magnetic_splitting",
    ],
    "out of scope: no quantum field, weak interaction, colour or particle spectrum in the postulates": [
        "lepton.anomalous_magnetic_moment", "qcd.alpha_s_running", "qcd.colour_factors", "unification.alpha_s", "hadron.glueball_mass", "hadron.multiplet_mass", "hadron.trajectory_mass", "particle.mass", "decay.lepton_flavour_ratio", "decay.leptonic_rate", "decay.michel_parameters", "collider.muon_pair_asymmetry", "collider.r_ratio", "collider.three_jet_energy_sharing", "collider.three_jet_fraction", "collider.total_cross_section", "collider.z_asymmetry_parameter", "neutrino.oscillation_parameters", "proton.parton_sums",
    ],
    "out of scope: thermodynamics and molecules are not made of this medium's postulates": [
        "phase.coexistence_slope", "fluid.sound_speed", "gas.sound_speed", "superfluid.vortex_dipole", "viscoelastic.shear_loss_peak",
    ],
    "out of scope: degenerate electrons hold a white dwarf up; the model has gravity and no quantum matter": [
        "star.white_dwarf_radius",
    ],
    "out of scope: the model has no electric charge, no electromagnetic field of its own and no quantum of light": [
        "em.force_law_exponent", "em.light_speed_from_units_ratio", "blackbody.radiation", "cathode_rays.mass_to_charge", "scattering.scattered_wavelength", "magnetism.rotation_field", "photoelectric.stopping_potential_difference", "contact.charge_density", "contact.charge_sign", "photon.compton_edge", "photon.pair_peaks",
    ],
    "out of scope: G is a constant of the medium taken from measurement, and this question may not use it": [
        "gravity.body_mean_density",
    ],
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for reason, names in REASONS.items():
    for name in names:
        observable(name)(decline(reason))
