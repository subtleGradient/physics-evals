"""What the model does not answer, and why, one line per group of observables.

An unanswered eval is drawn as out of scope and scores zero.  Nothing here computes anything.
"""
from pe_theory import Abstain, observable

REASONS = {
    "out of scope: the medium's constants are G, Lambda and one length; no nuclear energy or radius can be made of them without hbar and a mass, which the model does not have (the liquid-drop fit of 0.4 was dropped)": [
        "nucleus.binding_energy", "nucleus.charge_radius", "nucleus.mirror_binding_difference", "nucleus.separation_energies", "nucleus.shell_gaps", "nucleus.excitation_energy", "nucleus.neutron_skin", "nn.np_total_cross_section",
    ],
    "out of scope: the model has no hbar, no charge and no spin; the atomic answers of 0.4 were quantum electrodynamics at a lower order, imported as three postulates, and were dropped": [
        "atom.level_energy", "atom.ionization_energy", "constants.alpha", "constants.proton_electron_mass_ratio", "xray.k_alpha", "atomic_beam.magnetic_splitting",
    ],
    "out of scope: no weak interaction, no colour, no particle spectrum and no quantum field in the postulates": [
        "lepton.anomalous_magnetic_moment", "qcd.alpha_s_running", "qcd.colour_factors", "unification.alpha_s", "hadron.glueball_mass", "hadron.multiplet_mass", "hadron.trajectory_mass", "particle.mass", "decay.lepton_flavour_ratio", "decay.leptonic_rate", "decay.michel_parameters", "collider.muon_pair_asymmetry", "collider.r_ratio", "collider.three_jet_energy_sharing", "collider.three_jet_fraction", "collider.total_cross_section", "collider.z_asymmetry_parameter", "neutrino.oscillation_parameters", "proton.parton_sums",
    ],
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for reason, names in REASONS.items():
    for name in names:
        observable(name)(decline(reason))
