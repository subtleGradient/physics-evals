"""'t Hooft's cellular automaton interpretation: declined, with the reason.

The interpretation is built to give the predictions of quantum mechanics for every experiment done so far.
What it adds is a statement about what no quantum computer will ever do (arXiv:1405.1548, Sec. 5.8), which
no eval here can hold.
"""
from pe_theory import Abstain, observable

REASONS = {
    "bell.chsh": ("the cellular automaton interpretation reproduces the statistics of quantum mechanics by construction and "
                 "adds no number; those statistics are on the board as theories/superdeterminism (borrowed from status-quo) "
                 "and are not borrowed again here"),
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for name, reason in REASONS.items():
    observable(name)(decline(reason))
