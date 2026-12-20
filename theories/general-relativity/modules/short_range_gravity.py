"""The inverse-square law at short range.  Additive module (helper pk-gravity2b, session 3).

Chain.  General relativity in three space dimensions and one of time, weak static field of slowly moving
matter: the time-time component of the linearized Einstein equations is Poisson's equation,

    laplacian(Phi) = 4 pi G rho,

whose solution outside a point mass in three dimensions is Phi = -G M / r with no length in it (Gauss's
law in three dimensions; a massless field has no exp(-r/lambda)).  Corrections inside general relativity
are of relative size G M / (r c^2), below 1e-25 for laboratory masses, and are not of the Yukawa form.

What else could act between neutral, unmagnetized laboratory bodies in the Standard Model:
  - massive bosons (W, Z, Higgs, pions as composites): ranges below 2e-15 m (hbar / m_pion c, from
    memory), nine orders below the window;
  - two-neutrino exchange and graviton loops: power-law potentials, not exponentials, and far below the
    sensitivity (from memory; not computed here);
  - electromagnetism (Casimir, patch potentials, magnetic impurities): real and larger than gravity at
    these separations; the experiments shield or subtract them, and the eval asks about the coupling to
    mass only.

So the summed strength of Yukawa corrections of any range in the window is zero.  The zero rests on three
postulates of the status quo that this eval tests and that are not derived from anything deeper: the
number of space dimensions is three at these lengths, the graviton is massless and single, and there is no
light scalar or vector coupled to mass.  The answer does not depend on any input (the harness flags it
insensitive, which is the honest description).
"""
from pe_theory import observable


@observable("gravity.yukawa_strength")
def yukawa_strength(inputs, ctx):
    return {"yukawa_strength": 0.0}
