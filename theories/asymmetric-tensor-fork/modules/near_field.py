"""The yield law near home: a small system that falls in the field of the Galaxy (session 3, LEDGER.md addendum 2).

F1 is, in the fork's own words, a local constitutive law of the medium (modules/medium.py).  A law of a medium at a
point can depend only on the total field there, the Galaxy's included, and to conserve momentum it must hold in
divergence form,  div g = div[ nu(|g_N| / a0) g_N ]:  Milgrom's quasi-linear formulation (2010).  The pointwise form
g = nu g_N that the galaxy module uses is its special case for one isolated, spherical system.

At the Sun the Galaxy's field is of the order of a0, inside the transition of F1.  Two consequences are measured:
the attraction inside a wide binary is boosted, and the Sun's own field acquires a quadrupole along the direction
to the Galactic centre.  Both are computed by the library of theories/mond (modules/external_field.py, BORROWED,
not typed again), with the fork's yield function and its own a0 = c^2 / (2 pi R_h0).  The law is MOND's; what is the
fork's (the author's) in these cells is the tie of a0 to the Hubble radius, which moves the numbers by 0.3 per cent.
"""
from pe_theory import borrow, observable

import medium

external_field = borrow("mond", "modules/external_field.py", only=[])


@observable("binary.gravity_boost")
def gravity_boost(inputs, ctx):
    """Sphere-averaged attraction over G M / r^2 where the pair's own field is far below the Galaxy's: nu_e (1 + K_e / 3)
    with nu_e and its logarithmic slope K_e taken at the Newtonian field that produces the external acceleration."""
    ratio = inputs["external_acceleration_m_s2"] / medium.yield_acceleration(ctx)
    return {"gravity_boost": external_field.boost_quasilinear(medium.nu, ratio)}


@observable("orbit.external_field_quadrupole")
def external_field_quadrupole(inputs, ctx):
    """The quadrupole of the Sun's field induced by the Galaxy's (Milgrom's expression, in the borrowed library)."""
    return {"quadrupole_s2": external_field.quadrupole_s2(medium.nu, inputs["external_acceleration_m_s2"],
                                                          medium.yield_acceleration(ctx), inputs["gm_m3_s2"])}
