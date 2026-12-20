"""Coincidences of pulsed light behind beam splitters (evals/quantum): declined.

The row has a continuous wave and a classical electron that takes energy from it in proportion to the intensity
(modules/light.py).  Reading that electron as a photodetector that fires with a probability proportional to the
intensity is postulate S2 of semiclassical-radiation, whose matter is quantized; this row's matter is not, and no
classical author wrote about coincidence counting.  Until turn 5 the cell borrowed semiclassical-radiation's
calculation; it is now out of scope with that reason.
"""
from pe_theory import Abstain, observable


@observable("photon.pulsed_coincidence_ratio")
def pulsed_coincidence_ratio(inputs, ctx):
    raise Abstain("out of scope: a classical electron is not a detector that fires; counting coincidences needs a detector "
                  "that fires with probability proportional to the intensity, which is semiclassical-radiation's postulate "
                  "(quantized matter), not this theory's, and no classical author discussed coincidence counting")
