"""The picture Wheeler's delayed-choice experiment was designed to exclude.

Postulate: a photon is either a wave (it takes both paths and can interfere) or a particle (it takes one path),
and it settles which at the input beam splitter, from the apparatus as it stands at that moment: a wave if the
paths are then set to be recombined, a particle if not.  Nothing later changes its mind.

Consequence.  If the configuration is fixed beforehand, the photon always matches it: full fringes when the
paths are recombined, none when they are not.  If the configuration is chosen at random after the entry, the
one in place at the entry is right half of the time.  With the paths recombined, half of the photons are waves
(full fringes) and half are particles on one path (no fringes): visibility one half.  With the paths left
separate, a wave and a particle both give a click at one detector whatever the phase: no fringes.
"""
from pe_theory import observable


@observable("interference.delayed_choice")
def delayed_choice(inputs, ctx):
    if not inputs["paths_recombined"]:
        return {"fringe_visibility": 0.0}
    return {"fringe_visibility": 0.5 if inputs["choice_after_entry"] else 1.0}
