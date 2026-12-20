"""The model on the quantum-foundations evals: it is a local classical field theory.

P1-P7 describe fields with definite values (the medium's metric and phase) that obey local partial
differential equations fixed by initial data, and every excitation travels on the one light cone
(P2, P4).  Nothing in them is a wave function of several particles, a future boundary condition or an
influence outside the cone.  With analyser settings chosen freely, such a model is a local realistic
one (its hidden variables are the field values), so Bell's theorem applies to it: it can do no better
than the local bounds.  It has no atoms, photons or detectors of its own with which to say where inside
them it lies, so the Bell and GHZ cells are TODOs (todo.yaml); until 0.6 they ran the row
local-hidden-variables' code.  The one cell answered here needs only P4's reading of light as a wave.
"""
from pe_theory import observable


@observable("photon.delayed_choice_interferometer")
def delayed_choice_interferometer(inputs, ctx):
    # P4: light is a wave of a field on the medium.  A wave divides at a beam splitter: the two detectors
    # fire independently (alpha = 1), the recombined halves interfere fully, and apart nothing is modulated.
    return {"anticorrelation_alpha": 1.0, "visibility_closed": 1.0, "visibility_open": 0.0}
