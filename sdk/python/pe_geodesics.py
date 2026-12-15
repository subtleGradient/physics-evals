"""Observables of a static, spherically symmetric metric, computed numerically.

A theory of gravity that gives the field outside a non-rotating spherical body as

    ds^2 = -A(r) c^2 dt^2 + B(r) dr^2 + C(r) (dtheta^2 + sin^2(theta) dphi^2)

supplies three functions and gets every classical test from this file:

    from pe_geodesics import StaticMetric, perihelion_advance

    def schwarzschild(gm, c):
        rs = 2 * gm / c**2
        return StaticMetric(lambda r: 1 - rs / r, lambda r: 1 / (1 - rs / r), lambda r: r * r)

    perihelion_advance(schwarzschild(gm, c), a * (1 - e), a * (1 + e), c)    # rad per orbit

Nothing here knows which theory is being evaluated.  Test bodies follow timelike
geodesics, light follows null geodesics, ideal clocks read proper time and a
gyroscope is parallel-transported.  A theory in which one of these is not so
must not use the corresponding function.

Conventions (chosen so that every input is a coordinate-free statement)

  r        the theory's own radial coordinate, whatever it is; never an input.
  R        AREAL radius, circumference / (2 pi) = sqrt(C(r)).  Every position
           passed to a function below is an areal radius in metres; the library
           inverts C(r) = R^2 on the outer branch.  A metric written in isotropic
           coordinates and the same geometry written in areal coordinates
           therefore give identical answers (this is unit-tested).
  b        impact parameter of a light ray at infinity, c L / E, metres.
  t        Killing time, normalised so that A -> 1 at infinity.
  gm       the metric is the theory's business; by convention its far field
           must be Newtonian with the GM the caller was given (A -> 1 - 2GM/(r c^2)).
  c        the speed of light, m/s, passed where a time is involved.
  angles   radians.  Times in seconds.

Accuracy.  All arithmetic is done with mpmath at DPS decimal digits (default
50); A, B, C must therefore be written with ordinary arithmetic, or with the
exp, log, sqrt exported here, and must be analytic along the path.  Each
quadrature is applied to the difference between the integrand and its
Newtonian or flat-space value, in a variable that makes that reference
integrand constant (Gauss-Chebyshev for bound orbits, Gauss-Legendre for rays),
and is refined until two successive orders agree to TOLERANCE (default 1e-12)
relative to the relativistic effect itself.  Derivatives are mpmath numerical
derivatives at working precision.  The unit tests
(evals/gravity/tests/test_pe_geodesics.py) compare every function with the
closed forms of the Schwarzschild geometry, in areal and in isotropic
coordinates, from Mercury to the photon sphere; the worst relative error found
there is below 1e-10 of the effect.

Needs mpmath and numpy.  Functions return Python floats.
"""
import mpmath as mp
from numpy.polynomial.legendre import leggauss

__all__ = [
    "StaticMetric", "GeodesicError", "NoPhotonSphere", "exp", "log", "sqrt",
    "kepler_gm", "perihelion_advance", "light_deflection", "light_deflection_infinity",
    "light_travel_time", "shapiro_excess", "static_redshift", "circular_orbit_period",
    "geodetic_precession", "critical_impact_parameter", "photon_sphere",
]

DPS = 50
TOLERANCE = mp.mpf(10) ** -12

exp, log, sqrt = mp.exp, mp.log, mp.sqrt


class GeodesicError(Exception):
    """The requested orbit or ray does not exist in this metric."""


class NoPhotonSphere(GeodesicError):
    """C/A has no interior minimum: the metric has no circular light orbit, hence no shadow edge."""


class StaticMetric:
    """ds^2 = -A(r) c^2 dt^2 + B(r) dr^2 + C(r) dOmega^2.

    A, B are dimensionless, C is in m^2, r in metres.  The callables receive an
    mpmath number.  'name' is for error messages only.
    """

    def __init__(self, A, B, C, name="metric"):
        self.A, self.B, self.C, self.name = A, B, C, name

    def dA(self, r):
        return mp.diff(self.A, r)

    def dC(self, r):
        return mp.diff(self.C, r)

    def coordinate_radius(self, R):
        """The coordinate r of the sphere of areal radius R (outer branch)."""
        R = mp.mpf(R)
        target = R * R
        try:
            r = mp.findroot(lambda x: self.C(x) / target - 1, R)
        except (ValueError, ZeroDivisionError) as error:
            raise GeodesicError(f"{self.name}: no sphere of areal radius {float(R):.6g} m ({error})") from None
        if not (mp.im(r) == 0 and r > 0 and self.dC(r) > 0):
            raise GeodesicError(f"{self.name}: areal radius {float(R):.6g} m is not on the outer branch")
        return mp.re(r)


def _precise(function):
    def wrapped(*args, **kwargs):
        with mp.workdps(DPS):
            return float(function(*args, **kwargs))
    wrapped.__name__, wrapped.__doc__ = function.__name__, function.__doc__
    return wrapped


_NODES = {}


def _legendre(order):
    """Gauss-Legendre nodes and weights on [-1, 1] in double precision.

    Double precision is enough because the rules are only ever applied to the
    difference between an integrand and its flat-space value.
    """
    if order not in _NODES:
        nodes, weights = leggauss(order)
        _NODES[order] = [(mp.mpf(float(x)), mp.mpf(float(w))) for x, w in zip(nodes, weights)]
    return _NODES[order]


def _gauss_legendre(function, lower, upper, order):
    half, middle = (upper - lower) / 2, (upper + lower) / 2
    return half * mp.fsum(weight * function(middle + half * x) for x, weight in _legendre(order))


def _refine(rule, reference, floor=0, first=16, limit=2048):
    """Raise the order of a quadrature until its value has converged.

    The rule integrates a departure from a flat or Newtonian 'reference' value.
    Converged means: two successive orders agree to TOLERANCE relative to the
    departure (or to 'floor' when the departure is one small part of a larger
    effect), or the departure is zero to the working precision, taken as
    1e-30 of the reference at the default 50 digits.
    """
    previous, order = None, first
    nothing = abs(reference) * mp.mpf(10) ** (20 - mp.mp.dps)
    while order <= limit:
        value = rule(order)
        if previous is not None and abs(value - previous) <= max(TOLERANCE * max(abs(value), abs(previous), floor), nothing):
            return value
        previous, order = value, order * 2
    raise GeodesicError("quadrature did not converge; is the metric analytic along the path?")


def _or_zero(angle):
    """An angle that is zero to the working precision is returned as exactly zero."""
    return angle if abs(angle) > mp.mpf(10) ** (20 - mp.mp.dps) else mp.mpf(0)


def kepler_gm(semi_major_axis_m, period_s):
    """GM from Kepler's third law, 4 pi^2 a^3 / P^2 (exact in the Newtonian limit)."""
    return float(4 * mp.pi ** 2 * mp.mpf(semi_major_axis_m) ** 3 / mp.mpf(period_s) ** 2)


# --- bound orbits ---------------------------------------------------------------------------

@_precise
def perihelion_advance(metric, R_peri_m, R_apo_m, c=None):
    """Advance of the pericentre per radial period, radians: apsidal angle - 2 pi.

    The orbit is the timelike geodesic that turns at the spheres of areal radius
    R_peri_m and R_apo_m.  Exact in the metric (no post-Newtonian expansion).
    The speed of light is not needed: it enters only through the metric.
    """
    r1, r2 = metric.coordinate_radius(R_peri_m), metric.coordinate_radius(R_apo_m)
    if not r1 < r2:
        raise GeodesicError("need R_peri < R_apo")
    A1, A2, C1, C2 = metric.A(r1), metric.A(r2), metric.C(r1), metric.C(r2)
    # Turning points: eps / A - 1 - l2 / C = 0 at both, with eps = E^2/c^4 and l2 = L^2/c^2.
    ratio = (1 / A1 - 1 / A2) / (1 / C1 - 1 / C2)
    eps = 1 / (1 / A1 - ratio / C1)
    l2 = eps * ratio
    if not (eps > 0 and l2 > 0):
        raise GeodesicError(f"{metric.name}: no bound orbit between these radii")
    u_mid, u_half = (1 / r1 + 1 / r2) / 2, (1 / r1 - 1 / r2) / 2

    def integrand(psi):
        u = u_mid + u_half * mp.cos(psi)
        r = 1 / u
        radicand = eps / metric.A(r) - 1 - l2 / metric.C(r)
        if radicand <= 0:
            raise GeodesicError(f"{metric.name}: the orbit is not confined between these radii")
        # d(phi)/d(psi); its Newtonian value is exactly 1, and what is summed is the departure.
        return mp.sqrt(l2 * metric.B(r) / radicand) * u_half * mp.sin(psi) * r * r / metric.C(r) - 1

    def rule(order):
        # The integrand is a smooth function of cos(psi): the midpoint rule is Gauss-Chebyshev.
        return 2 * mp.pi / order * mp.fsum(integrand(mp.pi * (k + mp.mpf(1) / 2) / order) for k in range(order))

    return _refine(rule, 2 * mp.pi)


# --- light rays -----------------------------------------------------------------------------

def _periapsis(metric, b, guess):
    """Coordinate radius where a ray of impact parameter b turns: C/A = b^2, outer branch."""
    try:
        r0 = mp.findroot(lambda x: metric.C(x) / metric.A(x) / (b * b) - 1, guess)
    except (ValueError, ZeroDivisionError) as error:
        raise GeodesicError(f"{metric.name}: a ray with impact parameter {float(b):.6g} m has no turning point ({error})") from None
    r0 = mp.re(r0)
    slope = mp.diff(lambda x: metric.C(x) / metric.A(x), r0)
    if not (r0 > 0 and slope > 0):
        raise GeodesicError(f"{metric.name}: a ray with impact parameter {float(b):.6g} m is captured")
    return r0


def _excess_angle(metric, b, r0, s_end, floor=0):
    """Azimuth swept between the turning point r0 and r = r0 / cos(s_end), minus its flat value s_end."""
    if s_end < mp.mpf(10) ** -15:
        return mp.mpf(0)            # the observer sits at the turning point; the leg is empty

    def integrand(s):
        cosine = mp.cos(s)
        r = r0 / cosine
        A, B, C = metric.A(r), metric.B(r), metric.C(r)
        return mp.sqrt(B / C / (C / (A * b * b) - 1)) * r0 * mp.sin(s) / (cosine * cosine) - 1

    return _refine(lambda order: _gauss_legendre(integrand, mp.mpf(0), s_end, order), mp.pi / 2, floor)


@_precise
def light_deflection_infinity(metric, impact_parameter_m, c=None):
    """Total bending, radians, of a ray from infinity to infinity with impact parameter b."""
    b = mp.mpf(impact_parameter_m)
    r0 = _periapsis(metric, b, b)
    return _or_zero(2 * _excess_angle(metric, b, r0, mp.pi / 2))


@_precise
def light_deflection(metric, R_observer_m, elongation_rad, c=None):
    """Shift, radians, of the apparent direction of a source at infinity, away from the body.

    A static observer on the sphere of areal radius R_observer_m sees the source
    at the angle elongation_rad from the centre of the body.  Without the body
    the same source would be seen closer to the centre by the returned angle.
    At the limb of the Sun seen from 1 au this is the classical 1.75 arcsec to
    five parts in a million; at 90 degrees it is still 4 mas.
    """
    psi = mp.mpf(elongation_rad)
    if not 0 < psi < mp.pi:
        raise GeodesicError("elongation must lie strictly between 0 and pi")
    r_obs = metric.coordinate_radius(R_observer_m)
    sine = mp.sin(psi)
    b = sine * mp.sqrt(metric.C(r_obs) / metric.A(r_obs))
    r0 = _periapsis(metric, b, r_obs * sine)
    if r0 > r_obs:
        r0 = r_obs          # the observer sits at the turning point, to rounding
    # Flat space sweeps pi - psi exactly.  With s_obs = acos(r0 / r_obs) the flat parts of the two
    # legs are pi/2 and s_obs, so the shift is a small algebraic remainder plus two excess integrals.
    s_obs = mp.acos(r0 / r_obs)
    to_infinity = _excess_angle(metric, b, r0, mp.pi / 2)
    to_observer = _excess_angle(metric, b, r0, s_obs, floor=abs(to_infinity))
    if psi < mp.pi / 2:
        return _or_zero((psi - (mp.pi / 2 - s_obs)) + to_infinity + to_observer)
    return _or_zero((psi - (mp.pi / 2 + s_obs)) + to_infinity - to_observer)


def _leg_time(metric, b, r0, r_end, c):
    """Killing time from the turning point r0 out to coordinate radius r_end."""
    if r_end == r0:
        return mp.mpf(0)
    eta_end = mp.acosh(r_end / r0)

    def integrand(eta):
        r = r0 * mp.cosh(eta)
        A, B, C = metric.A(r), metric.B(r), metric.C(r)
        # c dt/d(eta) minus its flat value r0 cosh(eta), which integrates to sqrt(r_end^2 - r0^2)
        return mp.sqrt(B / A / (1 - A * b * b / C)) * r0 * mp.sinh(eta) - r0 * mp.cosh(eta)

    flat = mp.sqrt(r_end * r_end - r0 * r0)
    return (flat + _refine(lambda order: _gauss_legendre(integrand, mp.mpf(0), eta_end, order), flat)) / c


def _travel_time(metric, R1_m, R2_m, impact_parameter_m, c):
    c, b = mp.mpf(c), mp.mpf(impact_parameter_m)
    r1, r2 = metric.coordinate_radius(R1_m), metric.coordinate_radius(R2_m)
    r0 = _periapsis(metric, b, b)
    if r0 > min(r1, r2):
        raise GeodesicError("the ray does not reach its turning point between the two stations")
    return _leg_time(metric, b, r0, r1, c) + _leg_time(metric, b, r0, r2, c)


@_precise
def light_travel_time(metric, R1_m, R2_m, impact_parameter_m, c):
    """One-way Killing time, seconds, of a light signal between two static stations.

    The stations are on the spheres of areal radius R1_m and R2_m, on opposite
    sides of the point of closest approach, and the ray has impact parameter b.
    """
    return _travel_time(metric, R1_m, R2_m, impact_parameter_m, c)


@_precise
def shapiro_excess(metric, R1_m, R2_m, impact_parameter_m, c):
    """One-way light time minus the Euclidean time [sqrt(R1^2-b^2) + sqrt(R2^2-b^2)] / c, seconds.

    The reference is built from the same coordinate-free inputs (areal radii and
    impact parameter), so the excess is a property of the geometry.  To first
    order in GM for a metric with PPN parameter gamma it equals
    (1+gamma) GM/c^3 ln(4 R1 R2 / b^2) plus a term that does not depend on b
    as long as b << R1, R2; the difference between two impact parameters is what
    ranging experiments measure.
    """
    c, b = mp.mpf(c), mp.mpf(impact_parameter_m)
    euclid = (mp.sqrt(mp.mpf(R1_m) ** 2 - b * b) + mp.sqrt(mp.mpf(R2_m) ** 2 - b * b)) / c
    return _travel_time(metric, R1_m, R2_m, b, c) - euclid


# --- clocks ---------------------------------------------------------------------------------

@_precise
def static_redshift(metric, R_lower_m, R_upper_m, c=None):
    """nu_upper / nu_lower - 1 for identical static clocks compared by exchanged signals.

    Positive when the clock at R_upper_m runs fast: sqrt(A_upper / A_lower) - 1.
    """
    lower, upper = metric.coordinate_radius(R_lower_m), metric.coordinate_radius(R_upper_m)
    return mp.sqrt(metric.A(upper) / metric.A(lower)) - 1


# --- circular orbits and gyroscopes -----------------------------------------------------------

@_precise
def circular_orbit_period(metric, R_m, c):
    """Period, seconds of Killing time, of the circular geodesic of areal radius R_m."""
    r = metric.coordinate_radius(R_m)
    slope_A, slope_C = metric.dA(r), metric.dC(r)
    if not (slope_A > 0 and slope_C > 0):
        raise GeodesicError(f"{metric.name}: no circular orbit at this radius")
    return 2 * mp.pi / (mp.mpf(c) * mp.sqrt(slope_A / slope_C))


@_precise
def geodetic_precession(metric, R_m, c=None):
    """Precession of a gyroscope on a circular geodesic, radians per orbit.

    The spin is parallel-transported.  Its component in the orbital plane turns,
    relative to the distant stars and in the sense of the orbit, by
    2 pi [1 - sqrt(C' (C' - C A'/A) / (4 B C))] per revolution
    (Schwarzschild: 2 pi [1 - sqrt(1 - 3GM/(R c^2))]).
    """
    r = metric.coordinate_radius(R_m)
    A, B, C, slope_A, slope_C = metric.A(r), metric.B(r), metric.C(r), metric.dA(r), metric.dC(r)
    inside = slope_C * (slope_C - C * slope_A / A) / (4 * B * C)
    if inside < 0:
        raise GeodesicError(f"{metric.name}: no timelike circular orbit at this radius")
    return 2 * mp.pi * (1 - mp.sqrt(inside))


# --- photon sphere and shadow -----------------------------------------------------------------

def _photon_sphere(metric, r_scale_m, span):
    scale = mp.mpf(r_scale_m)
    lower, upper = scale * mp.mpf(span[0]), scale * mp.mpf(span[1])

    def squared_b(r):
        A, C = metric.A(r), metric.C(r)
        return C / A if (A > 0 and C > 0) else mp.inf

    def slope(r):
        return mp.diff(lambda x: mp.log(metric.C(x) / metric.A(x)), r)

    samples = 400
    grid = [lower * (upper / lower) ** (mp.mpf(k) / samples) for k in range(samples + 1)]
    values = [squared_b(r) for r in grid]
    # Walk inwards from the outer end while C/A falls: the first rise marks the outermost minimum.
    k = samples
    while k > 0 and values[k - 1] < values[k]:
        k -= 1
    if k in (0, samples):
        raise NoPhotonSphere(f"{metric.name}: C/A has no interior minimum between {float(lower):.4g} and {float(upper):.4g} m")
    inside, outside = grid[k - 1], grid[k + 1]
    for _ in range(200):
        if squared_b(inside) != mp.inf and slope(inside) < 0:
            break
        inside = (inside + grid[k]) / 2          # step out of the horizon
    try:
        r_ph = mp.findroot(slope, (inside, outside), solver="anderson")
    except (ValueError, ZeroDivisionError) as error:
        raise NoPhotonSphere(f"{metric.name}: could not locate the photon sphere ({error})") from None
    r_ph = mp.re(r_ph)
    if not inside <= r_ph <= outside:
        raise NoPhotonSphere(f"{metric.name}: could not locate the photon sphere")
    return r_ph, mp.sqrt(squared_b(r_ph))


@_precise
def critical_impact_parameter(metric, r_scale_m, span=(0.01, 1000.0), c=None):
    """Impact parameter b_c, metres, below which light from infinity is captured.

    It is the outermost minimum of sqrt(C/A) (the unstable circular light
    orbit that a ray from infinity meets first).  A distant observer at distance D sees a shadow of angular
    diameter 2 b_c / D.  r_scale_m is a length of the order of GM/c^2; the
    search covers span[0]..span[1] times it.  Raises NoPhotonSphere when C/A
    has no interior minimum there (for example in a conformally flat metric).
    """
    return _photon_sphere(metric, r_scale_m, span)[1]


@_precise
def photon_sphere(metric, r_scale_m, span=(0.01, 1000.0), c=None):
    """Areal radius, metres, of the circular light orbit (see critical_impact_parameter)."""
    r_ph, _ = _photon_sphere(metric, r_scale_m, span)
    return mp.sqrt(metric.C(r_ph))
