"""The figure of Jupiter as the Principia computes it (Book III, Prop. XIX).  Owner: pk-eras2.

Newton supposes the planet a fluid of uniform density and argues by proportion from the Earth.  For the Earth
he finds the equatorial diameter to the polar one as 230 to 229.  Then: "if the diurnal motion was accelerated
or retarded in any proportion, the centrifugal force would be augmented or diminished nearly in the same
duplicate proportion ... And if the density of the planet was augmented or diminished in any proportion ...
the difference of the diameters contrariwise would be diminished in proportion as the force of gravity is
augmented."  So the excess of the equatorial over the polar diameter, as a fraction of the polar one, is

    (1 / 229) (T_earth / T_planet)^2 (density of the Earth / density of the planet),

and with the Earth turning in 23h 56', Jupiter in 9h 56', and "their densities as 400 to 94 1/2" he prints
"as 1 to 9 1/3, nearly": diameters as 10 1/3 to 9 1/3.

This row answers what Newton printed.  The rotation period is read from the question; the density of Jupiter
is Newton's own (Prop. VIII, from the elongation of the outermost satellite and the diameter of the disc as he
took them there), NOT the satellite distance that the question supplies from Phaenomenon I, so the answer does
not move with the satellite inputs and the probes say so.  (With the question's satellite the same uniform
fluid gives an excess of (5/4) m = 0.140 of the polar diameter, a flattening of 0.122: the evals's README
prints both.)  "These things are so upon the supposition that the body of Jupiter is uniformly dense."

The four numbers below are typed from Prop. XIX; the strings are in data/hist2-principia/jupiter_figure.yaml
and are checked against the text there.
"""
from pe_theory import Abstain, observable

EARTH_ROTATION_S = 23 * 3600.0 + 56 * 60.0        # "revolves in 23h. 56'"
EARTH_EXCESS = 1.0 / 229.0                        # "as 230 to 229"
DENSITY_EARTH, DENSITY_JUPITER = 400.0, 94.5      # "their densities as 400 to 94 1/2"


@observable("planet.flattening_from_rotation")
def flattening_from_rotation(inputs, ctx):
    rotation = inputs["rotation_period_s"]
    if rotation <= 0:
        raise Abstain("the rotation period must be positive")
    excess_over_polar = EARTH_EXCESS * (EARTH_ROTATION_S / rotation) ** 2 * DENSITY_EARTH / DENSITY_JUPITER
    return {"flattening": excess_over_polar / (1.0 + excess_over_polar)}
