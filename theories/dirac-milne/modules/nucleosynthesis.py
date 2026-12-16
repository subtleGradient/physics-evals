"""Primordial helium: declined.  Additive module (helper pk-cross, session 3, at the lead's request)."""
from pe_theory import Abstain, observable

REASON = ("out of scope: the Dirac-Milne universe coasts, a(t) proportional to t; at a temperature of 1 MeV such a universe is about 10^8 times older than a "
          "radiation-dominated one, the weak interaction never freezes out, and the helium made depends on slow nuclear "
          "reactions (D + p -> 3He + gamma among them) whose measured rates are not on this machine.  The paper (arXiv:1110.3054, Sec. 4.1, Eq. 11) computes helium with a reaction network and fits the baryon-to-photon ratio to the observed abundance, 8.8e-9 to 9.6e-9, about 15 times the density handed out here; at the density of the eval it prints no number (its Fig. 4 is a figure).  Helium is an input of this row, not a prediction")


@observable("cosmo.primordial_helium")
def primordial_helium(inputs, ctx):
    raise Abstain(REASON)
