"""Equipartition applied to the radiation in a cavity (Rayleigh 1900, Jeans 1905; Einstein 1905, sec. 1).

Maxwell's theory gives 8 pi nu^2 / c^3 modes per unit volume and frequency; classical statistical
mechanics gives each the mean energy k T.  Hence

    rho = 8 pi nu^2 k T / c^3,

which is what Planck's law becomes for long waves.  Taken as the complete law it has no maximum, and
its integral over all frequencies diverges (Einstein 1905, sec. 1, in the Wikisource translation: "The
wider the range of frequencies of the resonators is chosen the bigger the radiation energy in the
space becomes, and in the limit we obtain" an infinite integral).
"""
from pe_theory import Abstain, observable


@observable("radiation.elementary_charge_from_constants")
def elementary_charge_from_constants(inputs, ctx):
    raise Abstain("in this theory the total radiation of a black body is infinite and its spectrum has no maximum: "
                  "the Stefan-Boltzmann constant and the displacement constant that the question supplies do not exist; "
                  "Boltzmann's constant would follow from the intensity at one long wavelength, which is not given")
