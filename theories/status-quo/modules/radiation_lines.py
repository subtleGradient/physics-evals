"""Gamma lines of radioactive nuclides in the status quo: taken from measurement, not computed here.

The standard tool would be the nuclear shell model with fitted effective interactions, nucleus by nucleus;
nothing of the kind is implemented, so the question is left unanswered rather than answered with a table.
"""
from pe_theory import Abstain, observable


@observable("nucleus.gamma_line")
def gamma_line(inputs, ctx):
    raise Abstain("the gamma rays of a radioactive nuclide are measured and tabulated (ENSDF), not computed by this theory's "
                  "nuclear module (a mass formula); a shell-model calculation is not implemented")
