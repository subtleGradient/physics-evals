"""Questions this row declines, each with its reason (a row of stances: see README.md)."""
from pe_theory import Abstain, observable

REASONS = {
    'qcd.alpha_s_running':
        'out of scope: the gauge theory described has four supersymmetries (hep-th/0312171, abstract) and a coupling that does not run; it is not the theory of the strong interaction',
    'orbit.perihelion_advance':
        "out of scope: the gravity the model contains is conformal supergravity (hep-th/0406051, abstract), not Einstein's",
    'particle.mass':
        'out of scope: a reformulation of the scattering amplitudes of a massless supersymmetric gauge theory; no particle masses',
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for name, reason in REASONS.items():
    observable(name)(decline(reason))
