"""Questions this row declines, each with its reason (a row of stances: see README.md)."""
from pe_theory import Abstain, observable

REASONS = {
    'cosmo.dark_energy_density':
        'out of scope: the cosmological constant is an input of the simulations (hep-th/0404156, abstract), not a result',
    'orbit.perihelion_advance':
        "out of scope: the sources show a four-dimensional geometry emerging at large scales (hep-th/0404156), not the recovery of general relativity's solar-system tests",
    'lorentz.photon_time_of_flight':
        'out of scope: the simulations of the source papers contain no matter and no light, so nothing propagates whose arrival time could be computed',
    'bell.chsh':
        'out of scope: the simulations of the source papers are of pure gravity, without matter',
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for name, reason in REASONS.items():
    observable(name)(decline(reason))
