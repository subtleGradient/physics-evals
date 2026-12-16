"""Wide binary stars in the field of the Galaxy (galaxies/wide-binaries).

In the quasi-static limit the scalar field of TeVeS obeys an equation of the aquadratic-Lagrangian
(AQUAL) type (Bekenstein 2004, arXiv:astro-ph/0403694, Sect. IV), which is nonlinear: the Galaxy's
field changes the attraction inside a binary.  The limit of a dominant external field is computed
by the module borrowed from theories/mond, with the interpolating function borrowed from there too
(the source leaves its function F free).
"""
from pe_theory import borrow, observable

mond = borrow("mond", "modules/galaxies.py", only=[])
external_field = borrow("mond", "modules/external_field.py", only=[])


@observable("binary.gravity_boost")
def gravity_boost(inputs, ctx):
    ratio = inputs["external_acceleration_m_s2"] / ctx.parameters["a0_m_s2"]
    return {"gravity_boost": external_field.boost_aquadratic(mond.nu, ratio)}


@observable("orbit.external_field_quadrupole")
def external_field_quadrupole(inputs, ctx):
    """The quadrupolar distortion of the Sun's field by the Galaxy's.  Milgrom's expression is exact for
    the quasi-linear field equation; for an equation of the aquadratic type, as here, it "slightly
    underestimates" the effect (Hees et al. 2015, arXiv:1510.01369, PDF p.7), so this answer is lenient."""
    return {"quadrupole_s2": external_field.quadrupole_s2(mond.nu, inputs["external_acceleration_m_s2"],
                                                          ctx.parameters["a0_m_s2"], inputs["gm_m3_s2"])}
