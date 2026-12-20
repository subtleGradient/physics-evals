"""Quantum-pack observables the medium claims (it says what a measurement is) and this directory does not yet
compute.  A TODO scores as an abstention; the reason says what would have to be written, from C1-C4."""
from pe_theory import Abstain, observable

REASONS = {
    "photon.pulsed_coincidence_ratio": "todo: a single emitter as a medium with one end that is split by a beam "
        "splitter into two legs (C1-C3 give the share through each leg; the timing of a second end is not written)",
    "photon.delayed_choice_interferometer": "todo: one medium whose end is split and recombined (C3 on a two-path "
        "end); not written",
    "interference.higher_order_term": "todo: C3 is quadratic in the coupling, so the third-order term is zero; the "
        "multi-path apparatus as a medium is not written",
    "interference.talbot_lau_relative_contrast": "todo: matter-wave gratings as boundaries of the medium; not written",
    "contextuality.square_product": "todo: sequential measurements of one end (a string whose end is clamped "
        "twice); C1-C3 do not yet say how a clamped end is released",
    "collapse.spontaneous_radiation_counts": "todo: the medium has no collapse; whether a string radiates while "
        "it is held is not written",
}


def _make(name, reason):
    @observable(name)
    def _todo(inputs, ctx):
        raise Abstain(reason)
    return _todo


for _name, _reason in REASONS.items():
    _make(_name, _reason)
