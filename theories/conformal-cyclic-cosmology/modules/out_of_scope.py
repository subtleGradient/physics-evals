"""Questions this row declines, each with its reason (a row of stances: see README.md)."""
from pe_theory import Abstain, observable

REASONS = {
    'cosmo.primordial_spectrum':
        'out of scope: there is no inflation (arXiv:1011.3706 p.1); the primordial fluctuations are attributed to the previous aeon and no spectrum is derived in the sources',
    'cosmo.dark_energy_density':
        'out of scope: a positive cosmological constant is assumed (arXiv:1011.3706 p.1), not predicted',
    'cosmo.distance_modulus':
        "out of scope: within an aeon the expansion is general relativity's with a cosmological constant and the same fitted inputs as Lambda-CDM; not attached, see README",
    'orbit.perihelion_advance':
        'out of scope: within an aeon gravity is general relativity; not attached, see README',
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for name, reason in REASONS.items():
    observable(name)(decline(reason))
