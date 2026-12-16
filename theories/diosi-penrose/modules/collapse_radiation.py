"""The Diosi-Penrose model's radiation: what the collapse noise makes charged matter emit.  Added by pk-limits (session 3).

Source: Donadi, Piscicchia, Curceanu, Diosi, Laubenstein and Bassi, arXiv:2111.13490 (page numbers of that PDF).

  R1  The collapse comes with a random force on every particle; accelerated charges radiate (p.4).
  R2  To first order in the noise, the number of photons emitted per unit time and unit frequency by N_a
      atoms of atomic number N is                                                     (Eq. 4, p.8)

          dGamma/domega = (2/3) G e^2 N^2 N_a / (pi^(3/2) epsilon_0 c^3 R0^3 omega)

      for photon energies of 10 to 1e5 keV.  The protons of a nucleus emit in phase (N^2); electrons are
      neglected.  The formula is the authors' result (their Supplementary Information); it is adopted
      here, not re-derived.  Per unit photon energy it is the same expression with omega replaced by E.
  R3  Penrose's choice of the one parameter: R0 is the spread of the wave function of the nucleus.  In a
      crystal R0 = sqrt(<u^2>) with <u^2> = B / (8 pi^2), B the Debye-Waller factor (p.17).

The eval hands over the sensitivity of the apparatus to a rate kappa N^2 / E per atom (counts = kappa x
sensitivity) and B.  So the answer is

    counts = [2 G e^2 / (3 pi^(3/2) epsilon_0 c^3)] / R0^3  x  sensitivity ,     R0 = sqrt(B / (8 pi^2)) .

Nothing is fitted.  Diosi's version leaves R0 free; it predicts no number here and is not what this
module answers.  One R0, that of the cooled germanium, is used for all the materials of the apparatus,
as in the paper; the copper and lead of the shield are warmer and their nuclei spread wider, which would
lower their share by a factor the paper does not give.
"""
import math

from pe_theory import observable

ANGSTROM_M = 1e-10


def smearing_length_m(debye_waller_b_angstrom2):
    """R3: root mean square displacement of a nucleus in the crystal."""
    return math.sqrt(debye_waller_b_angstrom2 / (8 * math.pi ** 2)) * ANGSTROM_M


def rate_coefficient_per_s(ctx, r0_m):
    """kappa of R2: the emission rate per atom is kappa N^2 / E per unit photon energy E."""
    constants = ctx.constants
    beta = 2 * constants["G"] * constants["e"] ** 2 / (3 * math.pi ** 1.5 * constants["epsilon_0"] * constants["c"] ** 3)
    return beta / r0_m ** 3


@observable("collapse.spontaneous_radiation_counts")
def excess_counts(inputs, ctx):
    r0 = smearing_length_m(inputs["debye_waller_b_angstrom2"])
    return {"excess_counts": rate_coefficient_per_s(ctx, r0) * inputs["z2_weighted_sensitivity_s"]}
