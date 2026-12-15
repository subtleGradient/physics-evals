"""Brans-Dicke theory outside one body, for the gravity pack.

Weak field: the parametrized post-Newtonian metric in isotropic coordinates with
gamma = (1 + omega)/(2 + omega) and beta = 1 (Will, arXiv:1403.7377, Table 3),

    ds^2 = -(1 - 2U + 2 beta U^2) c^2 dt^2 + (1 + 2 gamma U)(d rho^2 + rho^2 d Omega^2),   U = GM/(rho c^2),

truncated at that order: valid wherever U is small (the solar system, the Earth), and not near a
black hole.  The exact static solution of the theory is not in a source on this machine.  Bodies,
light, clocks and gyroscopes follow the metric (matter couples to g alone), so everything is
computed by sdk/python/pe_geodesics.py.

Black holes: 'black holes in Brans-Dicke theory are identical to their GR counterparts' (Will, Sec. 5.4,
citing Hawking and Thorne & Dykla): the shadow is that of the Schwarzschild metric.

Rotation: the dragging of frames scales as (1 + gamma + alpha_1/4)/2 (Will, Eq. 69), with alpha_1 = 0.
"""
import pe_gravity
from pe_geodesics import GeodesicError, StaticMetric
from pe_theory import Abstain, borrow, observable

relativity = borrow("status-quo", "modules/gravity.py", only=[])
BETA = 1


def gamma(ctx):
    w = ctx.parameters["omega_bd"]
    return (1.0 + w) / (2.0 + w)


def metric_for(ctx):
    g = gamma(ctx)

    def factory(gm, c):
        m = gm / c ** 2
        return StaticMetric(lambda r: 1 - 2 * m / r + 2 * BETA * (m / r) ** 2, lambda r: 1 + 2 * g * m / r,
                            lambda r: r * r * (1 + 2 * g * m / r), "post-Newtonian, Brans-Dicke")
    return factory


def answer(name, function, inputs, ctx):
    try:
        return {name: function(metric_for(ctx), inputs, ctx.constants["c"])}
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
def gyroscope(inputs, ctx):
    if "frame_dragging_mas_per_yr" in ctx.outputs:
        return {"frame_dragging_mas_per_yr": (1.0 + gamma(ctx)) / 2.0 * relativity.frame_dragging(inputs, ctx)}
    return answer("geodetic_mas_per_yr", pe_gravity.geodetic_mas_per_yr, inputs, ctx)


@observable("bh.shadow_diameter")
def shadow(inputs, ctx):
    return {"shadow_diameter_uas": pe_gravity.shadow_diameter_uas(relativity.schwarzschild, inputs)}
