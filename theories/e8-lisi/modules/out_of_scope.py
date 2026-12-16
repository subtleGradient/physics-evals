"""Questions this row declines, each with its reason (a row of stances: see README.md)."""
from pe_theory import Abstain, observable

REASONS = {
    'decay.proton_partial_rate':
        'out of scope: proton decay is predicted (arXiv:0711.0770 p.23) but no rate is given',
    'cosmo.dark_energy_density':
        'out of scope: Lambda = (3/4) phi^2 is printed (arXiv:0711.0770 p.26) but not evaluated by the author, who expects the constants to run (p.30); with the electroweak Higgs value it would be 88 orders of magnitude too large (README)',
    'particle.mass':
        "out of scope: masses 'arise from the vacuum expectation values of the various Higgs fields' (arXiv:0711.0770 p.29) and are not computed",
    'unification.alpha_s':
        'out of scope: unified couplings are stated (arXiv:0711.0770 p.29), but the particle content between the weak and unification scales, needed to run them, is not specified',
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for name, reason in REASONS.items():
    observable(name)(decline(reason))
