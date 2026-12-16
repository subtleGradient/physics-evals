"""Coincidences of pulsed light behind beam splitters (evals/quantum).  Added by pk-hom; additive to the row.

Local realism bounds the correlations between results obtained at distant places with freely chosen
settings (L1).  A single emitter behind one beam splitter has no settings, and a local model in which the
light of one pulse is a particle that takes one output gives no coincidences at all.  The row's postulates
therefore neither forbid nor predict the measured ratio, and it declines."""
from pe_theory import Abstain, observable


@observable("photon.pulsed_coincidence_ratio")
def pulsed_coincidence_ratio(inputs, ctx):
    raise Abstain("out of scope: local realism bounds correlations between distant settings; a local particle model gives "
                  "antibunching, and the CHSH inequalities do not constrain this ratio")
