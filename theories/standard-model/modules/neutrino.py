"""Neutrino masses and mixings in the status quo: inputs, not predictions.

The Standard Model extended by three neutrino masses has seven (Dirac) or nine (Majorana) more
parameters: three masses, three mixing angles and one or three phases.  Oscillation experiments
determine five combinations of them.  The theory predicts oscillation probabilities given those
numbers; it does not predict the numbers.  So every question of this observable is left unanswered.
"""
from pe_theory import Abstain, observable


@observable("neutrino.oscillation_parameters")
def oscillation_parameters(inputs, ctx):
    raise Abstain("masses and mixings are inputs of the three-neutrino extension of the Standard Model, not predictions")
