"""The particle pack is out of scope: nothing in P1-P11 contains the weak interaction, colour or the
particle spectrum.  The lowest-order answers of the Standard Model (theories/sm-lowest-order) could be
borrowed, as the gravity sector borrows general relativity; they are not, because no postulate of this
model leads to them and a borrowed cell would hide that.

One question is declined here explicitly because a postulate touches it.
"""
from pe_theory import Abstain, observable


@observable("lepton.anomalous_magnetic_moment")
def anomalous_magnetic_moment(inputs, ctx):
    raise Abstain("P9 shakes the flow's position, not its intrinsic rotation; Welton's own estimate of the moment has "
                  "the wrong sign, and the relativistic calculation is QED's, which this model does not contain")
