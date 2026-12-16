"""What string theory does not answer on these evals, and why.

The evals of the cosmology and particle packs ask for numbers (the expansion history, the Higgs
and W masses, the running couplings, decay rates) that in string theory depend on the choice of
compactification and fluxes.  No vacuum is singled out by the theory as understood today, and no
known vacuum reproduces the Standard Model with its measured parameters and a small positive
cosmological constant in a way that yields these numbers.  The honest entry is an abstention with
that reason, not the Standard Model's or Lambda-CDM's answer under another name.
"""
from pe_theory import Abstain, observable

VACUUM = "depends on the choice of vacuum (compactification and fluxes); no vacuum is selected by the theory"

COSMOLOGY = ["cosmo.distance_modulus", "cosmo.distance_modulus_absolute", "cosmo.bao", "cosmo.bao_absolute",
             "cosmo.hubble_rate", "cosmo.cmb_acoustic_scale", "cosmo.primordial_spectrum"]
PARTICLES = ["particle.mass", "qcd.alpha_s_running"]


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for name in COSMOLOGY:
    observable(name)(decline("the dark-energy density and the matter content: " + VACUUM))
for name in PARTICLES:
    observable(name)(decline("gauge group, couplings and particle masses: " + VACUUM))
