"""Wolfram Physics Project: the two questions nearest to its claims, declined with the reason.

The project proposes that space is a hypergraph rewritten by a simple rule, that special and general
relativity emerge from causal invariance in a continuum limit, and that quantum mechanics emerges from
the multiway (branching) evolution.  No rule has been selected, and the source papers compute no number
that a measurement in this repository could contradict.
"""
from pe_theory import Abstain, observable

REASONS = {
    "bell.chsh": ("the Wolfram model describes Bell violation qualitatively through branchlike (multiway) structure "
                 "(arXiv:2004.08210 Sec. 8) and computes no value of S for any experiment"),
    "gw.speed": ("arXiv:2004.14810 argues that the continuum limit of the causal graph obeys Einstein's equations; no rule "
                "is selected and no deviation from general relativity is computed"),
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for name, reason in REASONS.items():
    observable(name)(decline(reason))
