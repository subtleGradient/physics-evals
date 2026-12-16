"""Moffat's massive nonsymmetric gravity outside one body, far from it.

gr-qc/9411006, Sec. 5: in the short-range approximation (1/mu much larger than 2m) the static,
spherically symmetric solution is Wyman's, and "for 2m/r < 1 and 0 < s m^2/r^2 < 1 ... alpha and
gamma take the Schwarzschild form: gamma = 1/alpha = 1 - 2m/r" (Eq. 5.10), with the line element
ds^2 = gamma dt^2 - alpha dr^2 - r^2 dOmega^2 (Eq. 5.2).  That is all this module implements.

Assumed here and not printed in the paper: test bodies, light, clocks and gyroscopes follow the
symmetric part of the metric.  The paper's own words are that the theory "satisfies the standard
gravitational experimental tests" (Sec. 6).

Not answered: the shadow of a compact object.  The paper's object has no horizon; its field near
r = 2m is the full Wyman solution (Eqs. 5.6-5.9), which contains the free constant s, and the paper
does not say how light moves there.
"""
import pe_gravity
from pe_geodesics import GeodesicError, StaticMetric
from pe_theory import Abstain, observable


def far_field(gm, c):
    m = gm / c ** 2
    return StaticMetric(lambda r: 1 - 2 * m / r, lambda r: 1 / (1 - 2 * m / r), lambda r: r * r,
                        "Schwarzschild form, Moffat 1994 Eq. (5.10)")


def answer(name, function, inputs, ctx):
    try:
        return {name: function(far_field, inputs, ctx.constants["c"])}
    except GeodesicError as reason:
        raise Abstain(f"the far-field metric has no such orbit or ray: {reason}") from None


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
def gyroscope(inputs, ctx):
    if "frame_dragging_mas_per_yr" in ctx.outputs:
        raise Abstain("gr-qc/9411006 gives the static field only; the field of a rotating body is not in the paper")
    return answer("geodetic_mas_per_yr", pe_gravity.geodetic_mas_per_yr, inputs, ctx)


@observable("bh.shadow_diameter")
def shadow(inputs, ctx):
    raise Abstain("no horizon in this theory; the field near r = 2m depends on the free constant s of the Wyman "
                  "solution (gr-qc/9411006 Eqs. 5.6-5.9) and the paper does not give the paths of light there")
