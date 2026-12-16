"""Lande's g-formula (1921-1923), in today's notation.

Lande found by trial on the measured Zeeman patterns that a level of a multiplet splits in a weak field
into 2J + 1 sublevels g mu_B B apart with

    g = 3/2 + [S(S+1) - L(L+1)] / (2 J(J+1)),

which is  1 + [J(J+1) + S(S+1) - L(L+1)] / (2 J(J+1)).  In the vector model that followed it is what
one gets when the orbital angular momentum carries one magneton per unit and the other one (Lande's
"core", since 1925 the electron's spin) carries two, exactly.

The formula needs a level named by L, S and J.  Levels named in another coupling scheme are declined.
"""
from pe_theory import Abstain, observable


@observable("atom.lande_g")
def lande_g(inputs, ctx):
    if inputs["coupling"] != "LS":
        raise Abstain("out of scope: the formula is for levels named by L, S and J")
    total, orbital = inputs["j"], inputs["l"]
    if total <= 0.0:
        raise Abstain("a level with J = 0 does not split")
    spin = (inputs["multiplicity"] - 1.0) / 2.0
    jj = total * (total + 1.0)
    return {"g_factor": 1.0 + (jj + spin * (spin + 1.0) - orbital * (orbital + 1.0)) / (2.0 * jj)}
