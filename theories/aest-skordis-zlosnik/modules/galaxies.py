"""Galaxies and wide binaries in the Skordis-Zlosnik theory: the MOND limit, borrowed.

In the weak-field quasi-static limit the theory gives the MOND law when the gradient of the potential
is below a0 (arXiv:2007.00082, Eq. 1-2, requirement (ii)), with a free function J where theories/mond
has its interpolating function.  The module of theories/mond is borrowed whole (rotation curves, the
acceleration relation, Tully-Fisher, and lensing, for which the theory has Psi = Phi); it runs with this
row's a0.  The external-field limit for binaries is the aquadratic one (the scalar's equation is of
that type).
"""
from pe_theory import borrow, observable

mond = borrow("mond", "modules/galaxies.py")
external_field = borrow("mond", "modules/external_field.py", only=[])


@observable("binary.gravity_boost")
def gravity_boost(inputs, ctx):
    ratio = inputs["external_acceleration_m_s2"] / ctx.parameters["a0_m_s2"]
    return {"gravity_boost": external_field.boost_aquadratic(mond.nu, ratio)}


@observable("orbit.external_field_quadrupole")
def external_field_quadrupole(inputs, ctx):
    """The quadrupolar distortion of the Sun's field by the Galaxy's, with Milgrom's quasi-linear
    expression (lenient for an aquadratic equation: Hees et al. 2015, arXiv:1510.01369, PDF p.7)."""
    return {"quadrupole_s2": external_field.quadrupole_s2(mond.nu, inputs["external_acceleration_m_s2"],
                                                          ctx.parameters["a0_m_s2"], inputs["gm_m3_s2"])}
