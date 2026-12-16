"""Light from one emitter behind a beam splitter.  Added by pk-hom with the lead's authorisation (the row's
maintainers are released); additive to the row.

The first sentence of P4 claims radiation as an excitation of the medium, and modules/quantum.py already
answers the delayed-choice cell from it: a wave divides at a beam splitter and the two detectors fire
independently.  The same reading, applied to the zero-delay coincidences of a pulsed emitter behind ONE beam
splitter, gives <I^2>/<I I'> >= 1 for any classical wave (Cauchy-Schwarz).  The calculation is the row
semiclassical-radiation's, borrowed and declared; the answer is its minimum, 1.  Measured: 0.02.

The interferometer question (two successive pulses meeting at a beam splitter) is declined: P1-P7 contain
no emitter and do not say what phase successive pulses carry.  With unrelated phases a classical wave gives
1/2 there, which would fail; with a fixed phase relation it can give anything down to 0.
"""
from pe_theory import Abstain, borrow, observable

lender = borrow("semiclassical-radiation", "modules/pulsed_coincidences.py", exclude=["photon.pulsed_coincidence_ratio"])


@observable("photon.pulsed_coincidence_ratio")
def pulsed_coincidence_ratio(inputs, ctx):
    if inputs.get("arrangement") != "beam-splitter":
        raise Abstain("out of scope: P1-P7 contain no emitter and do not say what phase successive pulses carry; "
                      "with unrelated phases a classical wave gives 1/2, which would fail")
    return lender.pulsed_coincidence_ratio(inputs, ctx)
