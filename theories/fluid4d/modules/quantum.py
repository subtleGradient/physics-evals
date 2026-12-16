"""The model on the quantum-foundations evals: it is a local classical field theory, and it fails them.

P1-P7 describe fields with definite values (the medium's metric and phase) that obey local partial
differential equations fixed by initial data, and every excitation travels on the one light cone
(P2, P4).  Nothing in them is a wave function of several particles, a future boundary condition or an
influence outside the cone.  With analyser settings chosen freely, such a model is a local realistic
one (its hidden variables are the field values), so Bell's theorem applies to it: it can do no better
than the local bounds.  It has no atoms, photons or detectors of its own with which to say more, so it
answers the most favourable values its locality allows, which are the answers of the row
local-hidden-variables, borrowed.  The measurements violate them.
"""
from pe_theory import borrow, observable

borrow("local-hidden-variables", "modules/local_realism.py", exclude=["photon.delayed_choice_interferometer"])


@observable("photon.delayed_choice_interferometer")
def delayed_choice_interferometer(inputs, ctx):
    # P4: light is a wave of a field on the medium.  A wave divides at a beam splitter: the two detectors
    # fire independently (alpha = 1), the recombined halves interfere fully, and apart nothing is modulated.
    return {"anticorrelation_alpha": 1.0, "visibility_closed": 1.0, "visibility_open": 0.0}
