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


@observable("bell.ch_ratio")
def ch_ratio(inputs, ctx):
    """Clauser and Horne (1974), in Eberhard's form: for outcomes 'click' and 'no click' fixed by lambda and the
    local setting, every lambda that gives ++ at (a, b) gives +0 at (a, b'), or 0+ at (a', b), or ++ at (a', b').
    So P(++|ab) <= P(+0|ab') + P(0+|a'b) + P(++|a'b'), whatever the efficiencies and the background, and the
    ratio is at most 1.  The row answers 1, the most a local theory can say; the answer does not depend on the
    source or the angles, and a probe that says so is right."""
    return {"ch_ratio": 1.0}


@observable("ghz.four_photon")
def ghz_four_photon(inputs, ctx):
    """Each photon carries values X_i, Y_i = +-1.  Then X1 Y2 Y3 X4 = (X1 X2 X3 X4)(X1 Y2 X3 Y4)(X1 X2 Y3 Y4),
    and for numbers p1, p2, p3 = +-1 one has p1 + p2 + p3 - p1 p2 p3 <= 2.  Averaging over lambda:

        <xyyx> >= <xxxx> + <xyxy> + <xxyy> - 2.

    The row answers with that lower limit, the nearest a local model can come to the negative value quantum
    mechanics predicts.  For the MABK combination the local bound is 2 (Mermin 1990; Ardehali; Belinskii and
    Klyshko), and the row answers 2."""
    total = inputs["correlation_xxxx"] + inputs["correlation_xyxy"] + inputs["correlation_xxyy"]
    return {"correlation_xyyx": max(-1.0, total - 2.0), "mabk_value": 2.0}


@observable("bell.leggett")
def leggett(inputs, ctx):
    raise Abstain("locality alone does not bound this combination: its three correlations (a1,b1), (a2,b2), (a2,b3) share "
                  "no closed loop of settings, and a local model can make all three -1 (value 4).  Local realism is tested "
                  "by the CHSH combination of the same data, not by Leggett's")


@observable("interference.delayed_choice")
def delayed_choice(inputs, ctx):
    raise Abstain("one photon in one interferometer does not test locality: a local model with a wave on both paths and a "
                  "particle on one reproduces the fringes whenever the choice is made.  Bell's theorem needs two systems")
