"""The Galaxy's field inside the solar system: only the tide.  Additive module (helper pk-decisive, session 3).

Newtonian limit of general relativity.  Expand the Galactic potential about the Sun,

    Phi_G(x) = Phi_G(0) - g_e . x + (1/2) T_ij x^i x^j + ...,      T_ij = d_i d_j Phi_G.

The uniform term accelerates Sun and planets alike and drops out of their relative motion (in general
relativity: the strong equivalence principle).  The tide T_ij stays.  The eval's potential has the term
-(Q2/2) x^i x^j S_ij with S_ij = e_i e_j - delta_ij/3 and e toward the Galactic centre; the part of the tide
of that shape is its projection on S (S:S = 2/3),

    Q2 = -(3/2) T:S = -T_ee + (T_pp + T_zz)/2 .

For a circular speed v_c(R) in the Galactic plane, dPhi/dR = v_c^2/R = g_e, so with e the radial direction

    T_ee = d(v_c^2/R)/dR = -(g_e/R) (1 - 2 dln v_c/dln R),     T_pp = g_e/R,     T_zz = 4 pi G rho - T_ee - T_pp.

ASSUMPTION (an observed property of the Galaxy, not derived): the rotation curve is flat at the Sun.  Then

    Q2 = (3/2) g_e / R  +  2 pi G rho_local .

The first term is computed from the inputs.  The second, from the density of stars, gas and dark matter
at the Sun, needs a number that is not an input and is not computed; it is positive and of the same order,
so the answer is returned with an uncertainty equal to itself.  Both are three to four orders below the
Cassini error, which is the point: in this theory the external field does nothing inside the solar system.
"""
from pe_theory import observable


@observable("orbit.external_field_quadrupole")
def external_field_quadrupole(inputs, ctx):
    distance_m = inputs["galactocentric_distance_kpc"] * 1e3 * ctx.constants["pc"]
    in_plane = 1.5 * inputs["external_field_m_s2"] / distance_m
    return {"quadrupole_q2_s2": in_plane, "sigma": {"quadrupole_q2_s2": in_plane}}
