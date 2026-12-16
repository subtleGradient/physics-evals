"""Primordial helium: declined.  Additive module (helper pk-cross, session 3, at the lead's request)."""
from pe_theory import Abstain, observable

REASON = ("out of scope: an empty coasting universe has no account of the weak interaction or of nuclei of its own, and with the Standard Model's added the expansion law a(t) proportional to t changes everything; at a temperature of 1 MeV such a universe is about 10^8 times older than a "
          "radiation-dominated one, the weak interaction never freezes out, and the helium made depends on slow nuclear "
          "reactions (D + p -> 3He + gamma among them) whose measured rates are not on this machine")


@observable("cosmo.primordial_helium")
def primordial_helium(inputs, ctx):
    raise Abstain(REASON)
