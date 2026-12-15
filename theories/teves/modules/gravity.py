"""TeVeS outside one body, for the gravity pack.

"The PPN parameters of the theory have the values gamma = beta = 1 and xi = alpha_3 = zeta_i = 0"
(Will, arXiv:1403.7377, Sect. 3.3.5), in the regime where mu = 1.  The field of a static body is
therefore taken as the parametrized post-Newtonian metric with those values, in isotropic coordinates,

    ds^2 = -(1 - 2U + 2U^2) c^2 dt^2 + (1 + 2U)(d rho^2 + rho^2 d Omega^2) ,     U = GM / (rho c^2) ,

truncated at that order: valid where U is small (the solar system, the Earth) and not near a
compact object.  The exact static solution of the theory is not in a source on this machine, so
the shadow of a black hole is declined.  Frame dragging scales as (1 + gamma + alpha_1/4)/2 (Will,
Eq. 69) and alpha_1 depends on the couplings of the vector field, which the source leaves free:
declined as well.
"""
import pe_gravity
from pe_geodesics import GeodesicError, StaticMetric
from pe_theory import Abstain, observable


def post_newtonian(gm, c):
    m = gm / c ** 2
    return StaticMetric(lambda r: 1 - 2 * m / r + 2 * (m / r) ** 2, lambda r: 1 + 2 * m / r, lambda r: r * r * (1 + 2 * m / r),
                        "post-Newtonian, gamma = beta = 1")


def answer(name, function, inputs, ctx):
    try:
        return {name: function(post_newtonian, inputs, ctx.constants["c"])}
    except GeodesicError as reason:
        raise Abstain(f"the post-Newtonian metric has no such orbit or ray: {reason}") from None


@observable("orbit.perihelion_advance")
def perihelion(inputs, ctx):
    return answer("advance_arcsec_per_century", pe_gravity.perihelion_advance_arcsec_per_century, inputs, ctx)


@observable("light.deflection")
def deflection(inputs, ctx):
    return answer("deflection_arcsec", pe_gravity.deflection_arcsec, inputs, ctx)


@observable("light.shapiro_delay")
def shapiro(inputs, ctx):
    return answer("delay_change_us", pe_gravity.shapiro_delay_change_us, inputs, ctx)


@observable("clock.gravitational_redshift")
def redshift(inputs, ctx):
    return answer("fractional_frequency_shift", pe_gravity.redshift_fraction, inputs, ctx)


@observable("gyro.precession")
def precession(inputs, ctx):
    if "frame_dragging_mas_per_yr" in ctx.outputs:
        raise Abstain("frame dragging scales as (1 + gamma + alpha_1/4)/2 and alpha_1 depends on the vector couplings and on the cosmic "
                      "value of the scalar, which the source leaves free")
    return answer("geodetic_mas_per_yr", pe_gravity.geodetic_mas_per_yr, inputs, ctx)


@observable("bh.shadow_diameter")
def shadow(inputs, ctx):
    raise Abstain("needs the strong-field static solution of the theory, which is not in a source on this machine; the post-Newtonian "
                  "metric is not valid at the light ring")
