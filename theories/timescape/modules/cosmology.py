"""Distances in the timescape cosmology (Wiltshire), from the formulae printed in Dam, Heinesen and
Wiltshire, arXiv:1706.07236, Appendix A, p.13.

The model is not a Friedmann model: the universe is averaged over walls and voids (Buchert's equations), the
void volume fraction f_v grows with time, and observers in bound systems use clocks and rulers that differ
from the volume average ("dressed" quantities).  With t the volume-average time and Hbar0 the bare Hubble
constant (units here: Hbar0 = 1, c = 1), the tracker solution is

    f_v(t) = 3 f_v0 t / (3 f_v0 t + (1 - f_v0)(2 + f_v0))                                  (A7)
    1 + z  = (2 + f_v) f_v^(1/3) / (3 f_v0^(1/3) t)                                        (A6)
    d_A    = t^(2/3) integral_t^t0 2 dt' / ((2 + f_v(t')) t'^(2/3)),   d_L = (1 + z)^2 d_A    (A3, A4)
    H0 (dressed) = (4 f_v0^2 + f_v0 + 4) / (2 (2 + f_v0))   in units of Hbar0               (below A7)

and today is t0 = (2 + f_v0)/3, where f_v = f_v0 and z = 0.  The integral is done numerically in the variable
t'^(1/3) rather than with the closed form (A5).  The one parameter f_v0 is read from ctx.parameters.
derivations/check_printed.py reproduces two numbers the paper prints from these formulae.
"""
import numpy as np
from pe_theory import Abstain, observable

_NODES, _WEIGHTS = np.polynomial.legendre.leggauss(48)


def void_fraction(t, f0):
    return 3 * f0 * t / (3 * f0 * t + (1 - f0) * (2 + f0))


def one_plus_z(t, f0):
    f = void_fraction(t, f0)
    return (2 + f) * np.cbrt(f) / (3 * np.cbrt(f0) * t)


def time_of(z, f0):
    """Volume-average time at redshift z: bisection in ln t (1 + z falls monotonically with t)."""
    z = np.atleast_1d(np.asarray(z, dtype=float))
    today = (2 + f0) / 3
    low, high = np.full(z.shape, np.log(today) - 40.0), np.full(z.shape, np.log(today))
    for _ in range(80):
        middle = 0.5 * (low + high)
        later = one_plus_z(np.exp(middle), f0) > 1 + z        # redshift still too high: the time sought is later
        low, high = np.where(later, middle, low), np.where(later, high, middle)
    return np.exp(0.5 * (low + high))


def angular_distance(z, f0):
    """Dressed angular diameter distance in units of c / H0 (H0 the dressed Hubble constant)."""
    t, today = time_of(z, f0), (2 + f0) / 3
    s_low, s_high = np.cbrt(t), np.cbrt(today)
    half, centre = 0.5 * (s_high - s_low), 0.5 * (s_high + s_low)
    s = centre[:, None] + half[:, None] * _NODES[None, :]
    integral = half * np.sum(_WEIGHTS[None, :] * 6.0 / (2 + void_fraction(s ** 3, f0)), axis=1)
    dressed_h0 = (4 * f0 ** 2 + f0 + 4) / (2 * (2 + f0))
    return t ** (2.0 / 3.0) * integral * dressed_h0


@observable("cosmo.distance_modulus")
def distance_modulus(inputs, ctx):
    f0 = ctx.parameters["f_v0"]
    z_cmb = np.atleast_1d(np.asarray(inputs["z_cmb"], dtype=float))
    z_hel = np.atleast_1d(np.asarray(inputs.get("z_hel", z_cmb), dtype=float))
    luminosity = (1 + z_hel) * (1 + z_cmb) * angular_distance(z_cmb, f0)
    return {"mu_mag": 5 * np.log10(luminosity)}


@observable("cosmo.time_dilation")
def time_dilation(inputs, ctx):
    """The redshift of the formulae above is the one measured by observers in bound systems with their own
    clocks; signals emitted dt apart on a source's wall clock arrive (1 + z) dt apart on ours."""
    ratio = 1.0 + np.asarray(inputs["z"], dtype=float)
    answer = {"duration_ratio": ratio, "aging_rate": 1.0 / ratio}
    return {name: answer[name] for name in ctx.outputs}


NO_BAO = ("Seifert et al., arXiv:2412.15143 p.2: the standard BAO analysis assumes a Friedmann model to the drag "
          "epoch, 'which is not the case in timescape'; the compressed distances of the eval cannot be compared "
          "with the model without re-extracting them")
NO_H0 = ("the papers on this machine print a Hubble constant only for one worked example "
         "(gr-qc/0702082 p.37: 62.0 km/s/Mpc with f_v0 = 0.759); the supernova fits profile it out")


@observable("cosmo.bao")
def bao(inputs, ctx):
    raise Abstain(NO_BAO)


@observable("cosmo.hubble_rate")
def hubble_rate(inputs, ctx):
    raise Abstain(NO_H0)


@observable("cosmo.distance_modulus_absolute")
def distance_modulus_absolute(inputs, ctx):
    raise Abstain(NO_H0)


@observable("galaxy.surface_brightness_dimming")
def surface_brightness_dimming(inputs, ctx):
    """The dressed distances obey d_L = (1 + z)^2 d_A (arXiv:1706.07236 Eq. A3): the bolometric surface
    brightness of a given object falls as (1 + z)^-4, as in a Friedmann model."""
    return {"sb_dimming_exponent": np.full(len(np.atleast_1d(inputs["z_high"])), 4.0)}
