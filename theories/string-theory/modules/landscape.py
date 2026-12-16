"""What string theory does not answer on these evals, and why.

The evals of the particle pack ask for numbers (the Higgs and W masses, the running couplings) that
in string theory depend on the choice of compactification and fluxes.  No vacuum is singled out by
the theory as understood today, and no known vacuum reproduces the Standard Model with its measured
parameters in a way that yields these numbers.  The honest entry is an abstention with that reason.

(The cosmological constant is in the same position.  The cosmology pack is nevertheless answered,
in modules/low_energy.py, with the cosmological constant as a fitted input, because that is all the
status quo does with it; see the README.)
"""
from pe_theory import Abstain, observable

VACUUM = "depends on the choice of vacuum (compactification and fluxes); no vacuum is selected by the theory"

PARTICLES = ["particle.mass", "qcd.alpha_s_running"]


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for name in PARTICLES:
    observable(name)(decline("gauge group, couplings and particle masses: " + VACUUM))
