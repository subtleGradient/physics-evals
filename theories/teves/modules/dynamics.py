"""TeVeS where gravity moves.

The speed of gravitational waves against light is the theory's sharpest statement and is computed
here from the form of the physical metric (fields.py).  The rest of the pack depends on couplings
the source leaves free (the function F, the vector couplings c_i, k, the cosmic value of the
scalar) and is declined, except where the source states a number.
"""
import math

from pe_theory import Abstain, borrow, observable

mond = borrow("mond", "modules/galaxies.py", only=[])          # the interpolating function nu and nothing else


def flat_speed_squared_over_c2(ctx):
    kilometre = 1e3
    return (ctx.parameters["galactic_circular_speed_kms"] * kilometre / ctx.constants["c"]) ** 2


@observable("gw.speed")
def gw_speed(inputs, ctx):
    """The signal leaves our Galaxy's neighbourhood through the scalar field that holds the Galaxy's
    rotation curve flat.  Light is delayed by it, the wave is not (fields.py).

    Model of the path, all of it stated in theory.yaml: a straight radial line from the Sun's
    distance R0 from the Galactic centre out to r_max, where the Galaxy's field is taken to end;
    a rotation curve flat at the measured circular speed V, so that the scalar's force is V^2/r and
    phi(r) = -(V^2/c^2) ln(r_max / r).  The share of the path's length where light lags is small, so

        c / v_gw - 1  =  (1/D) Int_R0^r_max [exp(2 phi) - 1] dr  ~  -(2 V^2 / c^2) [r_max - R0 - R0 ln(r_max/R0)] / D .

    The integral is done in closed form: exp(2 phi) = (r/r_max)^s with s = 2 V^2/c^2, so with x = R0/r_max

        Int_R0^r_max [(r/r_max)^s - 1] dr = r_max [ -x (x^s - 1) - s (1 - x) ] / (1 + s) ,

    written with expm1 because s is of order 1e-6.  The host galaxy's own scalar field and the Newtonian
    part of V^2 near the Sun are left out; both make the number larger.
    """
    kiloparsec_per_megaparsec = 1e3
    start, end = ctx.parameters["sun_galactocentric_radius_kpc"], ctx.parameters["galactic_field_extent_kpc"]
    s = 2.0 * flat_speed_squared_over_c2(ctx)
    x = start / end
    lag = end * (-x * math.expm1(s * math.log(x)) - s * (1.0 - x)) / (1.0 + s)          # kpc of path, negative: light is late
    return {"c_over_vgw_minus_1": lag / (inputs["distance_mpc"] * kiloparsec_per_megaparsec)}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """The MOND law with the borrowed interpolating function, in the Newtonian regime: g_N (nu - 1).  With
    nu(y) = 1/(1 - exp(-sqrt y)) the excess is g_N exp(-sqrt y), zero to every digit at the planets.  (The
    external-field quadrupole of the Galaxy is a different question, which the eval does not ask.)"""
    newton = inputs["gm_m3_s2"] / inputs["orbit_radius_m"] ** 2
    return {"extra_acceleration_m_s2": newton * (float(mond.nu(newton / ctx.parameters["a0_m_s2"])) - 1.0)}


@observable("gravity.preferred_frame")
def preferred_frame(inputs, ctx):
    """xi = 0 is stated by the source.  alpha_1 and alpha_2 are given there as functions of the vector
    couplings, k and the asymptotic scalar (Will, Eqs. 50-55), with no values: declined."""
    if "xi" in ctx.outputs and len(ctx.outputs) == 1:
        return {"xi": 0.0}
    raise Abstain("alpha_1 and alpha_2 depend on the vector couplings c_i, on k and on the asymptotic value of the scalar "
                  "(Will 2014, Eqs. 50-55); the source gives no values")


FREE = "the prediction depends on the scalar coupling and the vector couplings, which the source on this machine leaves free"


@observable("binary.orbital_decay")
def orbital_decay(inputs, ctx):
    raise Abstain(FREE + "; Kramer et al. 2021 (Sect. VII B) work it out and find the theory excluded by the double pulsar for a natural coupling")


@observable("binary.post_keplerian")
def post_keplerian(inputs, ctx):
    raise Abstain(FREE + "; Kramer et al. 2021 (Sect. VII B) find the Einstein delay modified")


@observable("freefall.self_gravity")
def self_gravity(inputs, ctx):
    raise Abstain("the Nordtvedt parameter contains alpha_1 and alpha_2, which the source leaves free")


@observable("gravity.constant_drift")
def constant_drift(inputs, ctx):
    raise Abstain("the locally measured G depends on the cosmic value of the scalar; its evolution needs the function F, which the source leaves free")
