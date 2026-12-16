"""Magnetism from electrons on orbits: moment over angular momentum is e/2m.

An electron of charge -e and mass m on a closed orbit of area A and period T is a current -e/T
with magnetic moment -e A / T, and has angular momentum 2 m A / T (Kepler's area law).  The ratio is
gamma = -e / 2m whatever the shape of the orbit.

Larmor's theorem then says what rotation does: seen from a frame turning with the body at W, each
orbit precesses as it would at rest in a field W/gamma.  Barnett, Phys. Rev. 6, 239 (1915), eq. (8):
H = 2 (m/e) W, negative for negative carriers."""
import math

from pe_theory import Abstain, observable

GAUSS_PER_TESLA = 1.0e4
MAGNETIC = ("steel", "iron", "nickel", "cobalt")


@observable("magnetism.rotation_field")
def rotation_field(inputs, ctx):
    if inputs["material"] not in MAGNETIC:
        raise Abstain("out of scope: the theory speaks of bodies whose molecules carry permanent orbital currents")
    gamma = -ctx.constants["e"] / (2.0 * ctx.constants["m_e"])
    rotation = 2.0 * math.pi * inputs["rotation_rate_rps"]
    return {"intrinsic_field_gauss": rotation / gamma * GAUSS_PER_TESLA}


@observable("atomic_beam.magnetic_splitting")
def magnetic_splitting(inputs, ctx):
    """A classical atom is a small gyroscope with a magnet along its axis.  In a field the axis
    precesses about the field direction at a fixed angle (Larmor), and that angle can have any value:
    atoms leave the oven with their axes in all directions.  The force along the field gradient is
    proportional to the cosine of the angle, so the beam is drawn out into one continuous band with
    no gap in the middle: a single broadened beam.  The moment along the field has every value from
    -mu to +mu and no single one can be named."""
    if "moment_along_field_bohr_magnetons" in ctx.outputs:
        raise Abstain("out of scope: the moment along the field takes every value between the extremes; the theory does not fix the atom's moment")
    return {"beam_components": 1.0}
