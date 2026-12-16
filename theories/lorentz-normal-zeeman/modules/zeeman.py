"""The Zeeman effect in Lorentz's electron theory (1897).

Light is emitted by an electron of charge e and mass m bound elastically in the atom.  In a magnetic
field B the Lorentz force splits its oscillation into three: one along the field at the old frequency
and two circular ones shifted by

    +- e B / (4 pi m)

(Larmor's theorem: the whole motion precesses at e B / 2m).  Every line becomes the same triplet.

In the language of levels, a line's pattern is fixed by the g of its two levels; a triplet of that
spacing for every line is what g = 1 for every level gives, the value that belongs to any orbiting
charge with the ratio e/2m of magnetic moment to angular momentum.  The designation of the level does
not enter.
"""
from pe_theory import Abstain, observable


@observable("atom.lande_g")
def lande_g(inputs, ctx):
    if inputs["j"] <= 0.0:
        raise Abstain("a level with J = 0 does not split")
    return {"g_factor": 1.0}
