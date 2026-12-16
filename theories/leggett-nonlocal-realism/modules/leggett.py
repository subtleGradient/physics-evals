"""Leggett's class of nonlocal realistic theories (Leggett 2003), in the form tested by Groeblacher et al. 2007.

Postulates (Groeblacher et al., their assumptions 1 to 3): (1) realism: all outcomes are determined by
pre-existing properties; (2) the source emits pairs in which each photon has a definite polarization u, v, and
an ensemble of such pairs is a mixture over (u, v); (3) the local averages for a photon of polarization u obey
Malus' law, <A> = u . a.  Outcomes MAY depend on the distant setting: locality is not assumed.

What follows is one inequality (their Eq. 9), for settings a1, b1 in one plane of the Poincare sphere and a2, b2
in an orthogonal plane, b3 = a2, with correlation functions averaged over each plane:

    |E11(phi) + E23(0)| + |E22(phi) + E23(0)|  <=  4 - (4/pi) |sin(phi/2)|.

The row answers with the right-hand side: the largest value the class allows.  No constant, no parameter.
"""
import math

from pe_theory import Abstain, observable


def leggett_bound(phi):
    return 4.0 - (4.0 / math.pi) * abs(math.sin(phi / 2.0))


@observable("bell.leggett")
def leggett(inputs, ctx):
    return {"leggett_s": leggett_bound(math.radians(inputs["difference_angle_deg"]))}


@observable("bell.chsh")
def chsh(inputs, ctx):
    raise Abstain("the class does not fix the CHSH combination: with outcomes allowed to depend on the distant setting it "
                  "can exceed 2 for settings in one plane (Leggett 2003; Groeblacher et al. 2007 give an explicit model). "
                  "Its one sharp statement is the inequality tested in quantum/leggett-inequality")


@observable("bell.ch_ratio")
def ch_ratio(inputs, ctx):
    raise Abstain("the class is defined for outcomes +-1 with perfect detection and does not bound the Clauser-Horne ratio")


@observable("ghz.four_photon")
def ghz(inputs, ctx):
    raise Abstain("the class is defined for pairs of photons with definite individual polarizations; nothing is stated for four")
