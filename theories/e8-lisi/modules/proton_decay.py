"""E8 theory and proton decay: declined with the reason.  Additive module (fixer-2, session 3, at the request of the
reviewer audit-rows-b: the row's claims block lists proton decay and the row had no cell on the eval)."""
from pe_theory import Abstain, observable

REASON = ("out of scope: the paper says the theory 'predicts proton decay, as does any grand unified theory' "
          "(arXiv:0711.0770, p. 23) and gives no rate, lifetime or mass of the mediating field, so no number of "
          "events can be computed")


@observable("proton.decay_signal_events")
def proton_decay(inputs, ctx):
    raise Abstain(REASON)
