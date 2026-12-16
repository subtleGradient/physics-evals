"""What the model does not answer, and why, one line per group of observables.

An unanswered eval is drawn as out of scope and scores zero.  Nothing here computes anything.
"""
from pe_theory import Abstain, observable

REASONS = {
    "out of scope: the medium's constants are G, Lambda and one length; no nuclear energy or radius can be made of them without hbar and a mass, which the model does not have (the liquid-drop fit of 0.4 was dropped)": [
        "nucleus.binding_energy", "nucleus.charge_radius", "nucleus.mirror_binding_difference", "nucleus.separation_energies", "nucleus.shell_gaps", "nucleus.excitation_energy", "nucleus.neutron_skin", "nn.np_total_cross_section",
    ],
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for reason, names in REASONS.items():
    for name in names:
        observable(name)(decline(reason))
