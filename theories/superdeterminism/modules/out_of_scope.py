"""Superdeterminism declines every Bell-type question: by construction."""
from pe_theory import Abstain, observable

REASON = ("out of scope: if the analyser settings are correlated with the hidden state of the source, any set of "
          "correlations is possible; no published superdeterministic model computes these numbers from its own dynamics")

for name in ("bell.correlations", "bell.ch_ratio", "bell.correlation_scan", "photon.delayed_choice_interferometer",
             "ghz.fourth_correlation"):
    def decline(inputs, ctx, reason=REASON):
        raise Abstain(reason)
    observable(name)(decline)
