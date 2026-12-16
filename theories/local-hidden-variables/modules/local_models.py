"""Local realistic models of correlation experiments: the best any of them can do.

Postulates (Bell 1964; Clauser and Horne 1974): each system carries variables lambda fixed at the source; the
outcome at one station is a function of lambda and of that station's setting only; the settings are chosen
independently of lambda.  No constants, no parameters.

For two stations the row answers with an explicit model, Bell's own (1964, his second example): lambda is a
direction on the circle, each station reports the sign of the projection of lambda on its setting, and the
correlation is a triangle wave in the angle between the settings, +-(1 - 2|d|/pi).  It reaches the bound 2 of
the CHSH combination at every arrangement where the three equal angles are at most 60 degrees, and it is given
full contrast and perfect readout: a local model is not obliged to be noisy, so this is the most such a theory
can say.  The row fails wherever more than 2 is measured; that is what it is here for.
"""
import math

from pe_theory import Abstain, observable


def triangle(delta):
    """Correlation of sign(cos(x - lambda)) and sign(cos(x - delta - lambda)) for lambda uniform on the circle."""
    wrapped = (delta + math.pi) % (2.0 * math.pi) - math.pi
    return 1.0 - 2.0 * abs(wrapped) / math.pi


def local_correlation(theta_a, theta_b, zz, xx):
    """Bell's sign model, oriented as the source is: the sign of the Z correlation, and the mirror image
    (b -> -b) when the X correlation has the other sign."""
    sign = -1.0 if zz < 0 else 1.0
    mirror = -1.0 if zz * xx < 0 else 1.0
    return sign * triangle(theta_a - mirror * theta_b)


@observable("bell.chsh")
def chsh(inputs, ctx):
    a, b = inputs["setting_a_deg"], inputs["setting_b_deg"]
    if len(a) != 2 or len(b) != 2:
        raise Abstain("two settings per station are needed")
    zz, xx = inputs["correlation_zz"], inputs["correlation_xx"]
    e = [[local_correlation(math.radians(x), math.radians(y), zz, xx) for y in b] for x in a]
    return {"chsh_s": abs(e[0][0] + e[0][1] + e[1][0] - e[1][1])}
