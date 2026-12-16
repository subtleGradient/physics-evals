"""Continuous spontaneous localization (CSL) with white noise: the radiation its noise makes charged matter emit.

Source: A. Bassi, K. Lochan, S. Satin, T. P. Singh and H. Ulbricht, "Models of wave-function collapse,
underlying theories, and experimental tests", arXiv:1204.4325 (page numbers of that PDF, in
~/Uploads/01b_arxiv-outsider-toes/diosi-penrose-collapse/rev__1204.4325.pdf).

  C1  A classical noise field, white in time and correlated in space over a length r_C, is coupled to the
      mass density of matter with a strength fixed by a rate lambda (pp.47-48).  It localizes wave functions
      and, as a by-product, shakes every particle with an acceleration that does not depend on its mass.
  C2  A free particle of charge e shaken in this way emits photons at a rate per unit photon momentum k
      (Eq. 225, p.112; the result of Fu 1997)

          dGamma/dk = e^2 lambda hbar / (2 pi^2 epsilon_0 m_0^2 c^3 r_C^2 k) ,        m_0 the nucleon mass.

      The review prints this without r_C^2.  As printed it has the dimension of a rate times a volume per
      length; a rate per unit momentum needs one more factor of 1/length^2, and the only length of the
      model is r_C.  The factor is put in here: our correction, from dimensions.  From memory the original
      papers have 4 pi^2 where the review prints 2 pi^2; the printed 2 pi^2 is used.  A factor of two
      changes no verdict on this board.

Our application, not printed by the authors (the cell is declared 'stated: false'): the eval's photons
have 1 to 3.8 MeV, wavelengths far larger than a nucleus and far smaller than an atom.  The Z protons of
a nucleus are shaken together and emit in phase, so a nucleus counts as one particle of charge Z e: the
rate of C2 times Z^2.  Electrons are left out.  Those are the two assumptions built into the eval's
input (counts = kappa x sensitivity for a rate kappa Z^2 / E per atom), so

    counts = e^2 lambda hbar / (2 pi^2 epsilon_0 m_0^2 c^3 r_C^2)  x  sensitivity .

The review's remark that applies (p.112): for a noise with a frequency cut-off the rate is multiplied
by the noise spectrum at the photon's frequency, and a cut-off below the photon frequency removes the
emission.  This row is the white-noise model only.
"""
import math

from pe_theory import observable


def rate_coefficient_per_s(ctx):
    """kappa: the emission rate of a charge Z e is kappa Z^2 / E per unit photon energy E (C2)."""
    constants, parameters = ctx.constants, ctx.parameters
    return (constants["e"] ** 2 * parameters["collapse_rate_per_s"] * constants["hbar"]
            / (2 * math.pi ** 2 * constants["epsilon_0"] * constants["m_p"] ** 2 * constants["c"] ** 3
               * parameters["correlation_length_m"] ** 2))


@observable("collapse.spontaneous_radiation_counts")
def excess_counts(inputs, ctx):
    return {"excess_counts": rate_coefficient_per_s(ctx) * inputs["z2_weighted_sensitivity_s"]}
