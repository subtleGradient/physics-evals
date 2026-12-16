"""Milne's empty universe: the static-universe reduction of ultraviolet surface brightness.  Additive module (helper pk-decisive).

Declined, with the reason.  In an expanding Robertson-Walker metric the surface brightness per unit frequency
falls as (1 + z)^3 (modules/surface_brightness.py gives the bolometric (1 + z)^4), 2.2 to 5.5 magnitudes for
the eight pairs of the eval.  What the reduction of Lerner, Falomo & Scarpa would measure is that dimming
minus the change of the sizes of disc galaxies at fixed ultraviolet luminosity between z = 1-5 and today.
That change is a result of galaxy formation, which this row does not compute at all.  And the eight pairs were
matched in luminosity and in resolution with the distance c z / H0; with this row's distances they are not
matched samples, by factors far outside the range of the sensitivities the eval offers.
"""
from pe_theory import Abstain, observable

REASON = ("out of scope: needs the size evolution of disc galaxies at fixed ultraviolet luminosity, which an expanding "
          "model implies through galaxy formation and this row does not compute; and the pairs were matched with "
          "the distance c z / H0, so in this row's geometry they are not matched samples")


@observable("cosmo.surface_brightness_matched_pairs")
def surface_brightness_matched_pairs(inputs, ctx):
    raise Abstain(REASON)
