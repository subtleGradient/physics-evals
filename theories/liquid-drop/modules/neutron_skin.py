"""The neutron skin of a liquid drop: none.

The drop of this theory is a single incompressible fluid in which protons and neutrons are mixed
uniformly; its one length gives the radius R = r0 A^(1/3) of the sphere they share.  The rms radius
of either species is then sqrt(3/5) R, and

    R_n - R_p = 0        for every Z and N.

This is a consequence of the postulate, not a fit; no number of the theory enters.  (Letting the two
fluids separate costs surface-symmetry energy and gains Coulomb energy; that is the droplet model,
with two further coefficients, which is another theory.)
"""
import math

from pe_theory import Abstain, observable


def rms_radius_fm(mass_number, ctx):
    """rms radius of a uniform sphere of radius r0 A^(1/3): sqrt(3/5) R (the same expression as the charge radius)."""
    return math.sqrt(3 / 5) * ctx.parameters["r0_fm"] * mass_number ** (1 / 3)


@observable("nucleus.neutron_skin")
def neutron_skin(inputs, ctx):
    z, n = inputs["Z"], inputs["N"]
    if z < 1 or n < 1:
        raise Abstain("a skin needs both protons and neutrons")
    # Both species fill the sphere of the whole drop, of A = Z + N nucleons.
    neutron_radius = rms_radius_fm(z + n, ctx)
    proton_radius = rms_radius_fm(z + n, ctx)
    return {"neutron_skin_fm": neutron_radius - proton_radius}
