"""Glueballs in the MIT bag model: gluon modes confined to a static spherical cavity.

A gluon in a cavity of radius R has transverse-electric and transverse-magnetic
modes whose frequencies are x / R, x being roots of the boundary conditions
(colour field normal to the surface vanishes for the magnetic field of TE modes
and the tangential electric condition for TM modes):

    TE, l = 1:   d/dx [x j_1(x)] = 0      lowest root 2.744
    TM, l = 1:   j_1(x) = 0               lowest root 4.493

The energy of a bag with modes x_i is  E(R) = (sum x_i - Z0) / R + (4 pi / 3) B R^3,
minimized over R:  E = (4/3) (4 pi B)^(1/4) (sum x_i - Z0)^(3/4).
B (the bag pressure) and Z0 (the zero-point constant) are the values fitted to
the light hadrons by DeGrand, Jaffe, Johnson and Kiskis (1975); from memory.
Which J^PC each pair of modes makes is from Jaffe and Johnson (1976); from memory.
The colour-magnetic interaction between the gluons, which splits states built
on the same modes (0++ from 2++), is left out.
"""
import math

from pe_theory import Abstain, observable
from scipy.optimize import brentq
from scipy.special import spherical_jn

# (spin, parity, charge parity) -> cavity modes occupied
CONTENT = {
    (0, 1, 1): ("TE", "TE"), (2, 1, 1): ("TE", "TE"),
    (0, -1, 1): ("TE", "TM"), (2, -1, 1): ("TE", "TM"),
    (1, 1, -1): ("TE", "TE", "TE"), (3, 1, -1): ("TE", "TE", "TE"),
}


def mode_roots():
    te = brentq(lambda x: spherical_jn(1, x) + x * spherical_jn(1, x, derivative=True), 1.0, 4.0)
    tm = brentq(lambda x: spherical_jn(1, x), 3.0, 6.0)
    return {"TE": te, "TM": tm}


@observable("hadron.glueball_mass")
def glueball_mass(inputs, ctx):
    modes = CONTENT.get((int(inputs["spin"]), int(inputs["parity"]), int(inputs["charge_parity"])))
    if modes is None or int(inputs["isospin"]) != 0:
        raise Abstain("out of scope: no assignment of these quantum numbers to the lowest cavity modes is carried here")
    roots = mode_roots()
    p = ctx.parameters
    total = sum(roots[mode] for mode in modes) - p["bag_zero_point_z0"]
    pressure = p["bag_constant_quarter_mev"] ** 4
    return {"mass_mev": 4 / 3 * (4 * math.pi * pressure) ** (1 / 4) * total ** (3 / 4)}
