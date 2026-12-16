"""Questions that Maxwell's equations alone do not answer, with the reason."""
from pe_theory import Abstain, observable


@observable("blackbody.radiation")
def blackbody(inputs, ctx):
    raise Abstain("out of scope: the field equations do not say how thermal energy is shared among the modes of a cavity; "
                  "with classical equipartition the emission is infinite (row rayleigh-jeans)")
