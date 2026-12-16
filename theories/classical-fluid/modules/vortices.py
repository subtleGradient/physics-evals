"""Line vortices in Euler's ideal fluid.

A straight vortex of circulation Gamma and core radius a, in a layer of fluid whose density falls
from the centre to zero at radius R, drifts round the centre at an angular rate of order
(Gamma / (2 pi R^2)) ln(R/a): the local-induction velocity of a vortex in a density gradient.  A
second vortex of circulation -Gamma at distance d carries it along at Gamma / (2 pi d).  The pair is at
rest where the two cancel.  Gamma drops out of that condition; ln(R/a) does not.

Euler's equations contain no length: a is whatever the initial condition made it, Kelvin's theorem
then keeps Gamma, and for the point vortex (a -> 0) the drift is unbounded.  The theory has no
definite answer and says so.
"""
from pe_theory import Abstain, observable


@observable("superfluid.vortex_dipole")
def vortex_dipole(inputs, ctx):
    raise Abstain("out of scope: an ideal classical fluid has no quantum of circulation and no vortex-core size; "
                  "the rest separation depends on ln(cloud radius / core radius), which Euler's equations leave undetermined")
