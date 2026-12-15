"""The gravity pack (evals/gravity) for theories that state a static, spherically symmetric metric.

A theory supplies one function and answers six observables:

    from pe_geodesics import StaticMetric
    from pe_gravity import register

    def metric(gm, c):                      # GM in m^3/s^2, c in m/s
        rs = 2 * gm / c**2
        return StaticMetric(lambda r: 1 - rs / r, lambda r: 1 / (1 - rs / r), lambda r: r * r)

    register(metric)

The theory must list "c" among its constants.  register() takes switches, so
that a theory in which, say, light follows the metric but bodies and clocks do
not can answer those itself:

    matter   orbit.perihelion_advance          (test bodies on timelike geodesics)
    light    light.deflection, light.shapiro_delay, bh.shadow_diameter   (null geodesics)
    clocks   clock.gravitational_redshift      (ideal clocks read proper time)
    gyros    gyro.precession, geodetic case    (parallel transport); the frame-dragging
             case is not a property of a static metric: pass frame_dragging=function(inputs, ctx)
             returning mas/yr, or the theory abstains on it with the reason given.

This file holds the unit conventions of the evals and nothing else; all physics
is in pe_geodesics.py and in the metric.  The functions below can also be
called directly.

Inputs and outputs (see evals/gravity/OBSERVABLES.md)

  orbit.perihelion_advance      semi_major_axis_m, eccentricity, orbital_period_s
                                -> advance_arcsec_per_century   (GM from Kepler's third law;
                                   the apsides a(1 -+ e) are read as areal radii)
  light.deflection              gm_m3_s2, observer_distance_m, elongation_deg -> deflection_arcsec
  light.shapiro_delay           gm_m3_s2, emitter_distance_m, reflector_distance_m,
                                impact_parameter_near_m, impact_parameter_far_m -> delay_change_us
                                (round trip: excess at the near geometry minus excess at the far one)
  clock.gravitational_redshift  gm_m3_s2, lower_radius_m, upper_radius_m -> fractional_frequency_shift
  gyro.precession               gm_m3_s2, orbit_radius_m -> geodetic_mas_per_yr   (Julian year)
  bh.shadow_diameter            theta_g_uas -> shadow_diameter_uas   (the metric is evaluated with
                                GM = c = 1: this assumes the theory has no other length scale near the hole)
"""
import math

import pe_geodesics as geodesics

ARCSEC = math.pi / 648000.0                 # radians
JULIAN_YEAR_S = 365.25 * 86400.0
JULIAN_CENTURY_S = 100.0 * JULIAN_YEAR_S


def perihelion_advance_arcsec_per_century(metric_factory, inputs, c):
    a, e, period = inputs["semi_major_axis_m"], inputs["eccentricity"], inputs["orbital_period_s"]
    metric = metric_factory(geodesics.kepler_gm(a, period), c)
    per_orbit = geodesics.perihelion_advance(metric, a * (1.0 - e), a * (1.0 + e))
    return per_orbit / ARCSEC * JULIAN_CENTURY_S / period


def deflection_arcsec(metric_factory, inputs, c):
    metric = metric_factory(inputs["gm_m3_s2"], c)
    return geodesics.light_deflection(metric, inputs["observer_distance_m"], math.radians(inputs["elongation_deg"])) / ARCSEC


def shapiro_delay_change_us(metric_factory, inputs, c):
    metric = metric_factory(inputs["gm_m3_s2"], c)
    stations = inputs["emitter_distance_m"], inputs["reflector_distance_m"]
    near = geodesics.shapiro_excess(metric, *stations, inputs["impact_parameter_near_m"], c)
    far = geodesics.shapiro_excess(metric, *stations, inputs["impact_parameter_far_m"], c)
    return 2.0 * (near - far) * 1e6


def redshift_fraction(metric_factory, inputs, c):
    metric = metric_factory(inputs["gm_m3_s2"], c)
    return geodesics.static_redshift(metric, inputs["lower_radius_m"], inputs["upper_radius_m"])


def geodetic_mas_per_yr(metric_factory, inputs, c):
    metric = metric_factory(inputs["gm_m3_s2"], c)
    radius = inputs["orbit_radius_m"]
    per_orbit = geodesics.geodetic_precession(metric, radius)
    return per_orbit / ARCSEC * 1e3 * JULIAN_YEAR_S / geodesics.circular_orbit_period(metric, radius, c)


def shadow_diameter_uas(metric_factory, inputs, c=None):
    return 2.0 * geodesics.critical_impact_parameter(metric_factory(1.0, 1.0), 1.0) * inputs["theta_g_uas"]


def post_newtonian_parameters(metric_factory):
    """(gamma, beta) of a metric, read off from what it does in a weak field.

    gamma from the bending of a distant ray, (1 + gamma)/2 = deflection / (4 GM / (c^2 b)); beta from the
    advance of a wide orbit, (2 + 2 gamma - beta)/3 = advance / (6 pi GM / (c^2 p)).  Each ratio is
    evaluated at two distances and extrapolated to infinite distance, which leaves an error of about
    1e-9.  No expansion of the metric is assumed, so the numbers mean something only if the metric has
    the Newtonian limit (in units GM = c = 1, g_tt -> -(1 - 2/r)).
    """
    metric = metric_factory(1.0, 1.0)

    def light(b):
        return geodesics.light_deflection_infinity(metric, b) * b / 4.0

    def orbit(a, e=0.5):
        return geodesics.perihelion_advance(metric, a * (1.0 - e), a * (1.0 + e)) * a * (1.0 - e * e) / (6.0 * math.pi)

    far = 1.0e6
    gamma = 2.0 * (2.0 * light(2.0 * far) - light(far)) - 1.0
    beta = 2.0 + 2.0 * gamma - 3.0 * (2.0 * orbit(2.0 * far) - orbit(far))
    return gamma, beta


def register(metric_factory, matter=True, light=True, clocks=True, gyros=True, frame_dragging=None):
    """Register the gravity observables of a static metric with pe_theory (see the module docstring)."""
    from pe_theory import Abstain, observable

    def speed_of_light(ctx):
        if "c" not in ctx.constants:
            raise RuntimeError('pe_gravity needs the constant "c": list it under constants in the theory manifest')
        return ctx.constants["c"]

    def answer(name, function):
        def handler(inputs, ctx):
            try:
                return {name: function(metric_factory, inputs, speed_of_light(ctx))}
            except geodesics.GeodesicError as reason:
                raise Abstain(f"the metric has no such orbit or ray: {reason}") from None
        return handler

    def precession(inputs, ctx):
        if "frame_dragging_mas_per_yr" in ctx.outputs:
            if frame_dragging is None:
                raise Abstain("a static metric says nothing about the field of a rotating body")
            return {"frame_dragging_mas_per_yr": frame_dragging(inputs, ctx)}
        if not gyros:
            raise Abstain("this theory does not state how a gyroscope is transported")
        return answer("geodetic_mas_per_yr", geodetic_mas_per_yr)(inputs, ctx)

    if matter:
        observable("orbit.perihelion_advance")(answer("advance_arcsec_per_century", perihelion_advance_arcsec_per_century))
    if light:
        observable("light.deflection")(answer("deflection_arcsec", deflection_arcsec))
        observable("light.shapiro_delay")(answer("delay_change_us", shapiro_delay_change_us))
        observable("bh.shadow_diameter")(answer("shadow_diameter_uas", shadow_diameter_uas))
    if clocks:
        observable("clock.gravitational_redshift")(answer("fractional_frequency_shift", redshift_fraction))
    if gyros or frame_dragging is not None:
        observable("gyro.precession")(precession)
