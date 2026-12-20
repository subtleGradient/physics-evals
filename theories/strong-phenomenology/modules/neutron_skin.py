"""The neutron skin in the status quo: not computed here.

The nuclear module of this theory is a mass formula with shell terms and a formula for the charge
radius.  It has no neutron density.  The standard way to obtain R_n - R_p is a self-consistent
mean-field (energy-density-functional) calculation, which is not implemented; so the question is
left unanswered rather than answered with a guess.
"""
from pe_theory import Abstain, observable


@observable("nucleus.neutron_skin")
def neutron_skin(inputs, ctx):
    raise Abstain("no neutron density in the nuclear module (charge-radius formula only); the mean-field calculation is not implemented")
