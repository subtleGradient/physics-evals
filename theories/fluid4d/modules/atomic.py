"""P8-P10: atoms as stationary flows of a second-gradient (Korteweg) fluid.

One electron (P8).  The Madelung form of the wave equation is a Korteweg fluid with
capillarity hbar^2/(4 m^2 rho).  Its Lorentz-covariant version for a flow that carries
intrinsic rotation is the hydrodynamic form of Dirac's equation (Takabayasi 1957), whose
stationary states around a Coulomb centre have

    E(n, j) = m c^2 f(n, j),   f = [1 + (Z alpha)^2 / (n - k + sqrt(k^2 - (Z alpha)^2))^2]^(-1/2),  k = j + 1/2.

The nucleus moves.  The rest energy of the pair is the invariant mass of two bodies whose
relative motion has the energy factor f (P2 and P4: one light cone for both),

    E = sqrt(M^2 + m^2 + 2 M m f) c^2,

which to first order in the binding is the reduced-mass rule, binding = mu c^2 (1 - f), and
contains the leading relativistic recoil -mu^2 c^2 (1 - f)^2 / 2(M + m) (Brezin, Itzykson and
Zinn-Justin 1970; Todorov 1971).  The nucleus has a size: an s flow sees the charge spread over
the given rms radius r_N, which binds it less by (2/3) (Z alpha)^4 mu c^2 (mu r_N c / hbar)^2 / n^3.

Fluctuations (P9).  Each transverse mode of the medium carries hbar omega / 2.  A flow of
mass m is shaken by them through <dr^2> = (2 alpha / pi) (hbar / m c)^2 ln(omega_max / omega_min)
(Welton 1948), and sees the Coulomb potential smeared: dE = <dr^2> <laplacian V> / 6, i.e.

    dE(n, l = 0) = (4 / 3) (alpha / pi) (Z alpha)^4 mu c^2 (mu / m)^2 / n^3 * ln(omega_max / omega_min),

zero for l > 0.  omega_max = m c^2 / hbar (above it the flow is relativistic and does not
follow); omega_min is computed in fluctuations.py as the frequency below which the bound
flow no longer responds as a free one (the logarithmic mean of its own excitation
frequencies, Bethe 1947).  What the argument leaves out (the medium's polarization, the
shaking of the intrinsic rotation) is of the order of the coefficient of the logarithm and
is stated as the uncertainty.

Two electrons (P10): see twoelectron.py.
"""
import math

from pe_theory import Abstain, observable

import fluctuations
import twoelectron


def reduced_mass_ratio(inputs, ctx):
    """mu / m_e."""
    nucleus = inputs["nuclear_mass_u"] * ctx.constants["m_u"] / ctx.constants["m_e"]
    return nucleus / (1.0 + nucleus)


def nuclear_radius(inputs, ctx):
    """rms charge radius of the nucleus in units of hbar / (m_e c); zero if not given."""
    compton = ctx.constants["h"] / (2.0 * math.pi * ctx.constants["m_e"] * ctx.constants["c"])
    return inputs.get("nuclear_charge_radius_fm", 0.0) * 1e-15 / compton


def dirac_binding(z_alpha, n, j):
    """1 - f(n, j): the binding energy in units of m c^2, without cancellation."""
    k = j + 0.5
    if k <= z_alpha:
        raise Abstain("Z alpha exceeds j + 1/2: no stationary flow around a point charge")
    x = (z_alpha / (n - k + math.sqrt(k * k - z_alpha * z_alpha))) ** 2
    root = math.sqrt(1.0 + x)
    return x / (root * (1.0 + root))


def fluctuation_unit(z_alpha, alpha, n, ratio):
    """(alpha / pi) (Z alpha)^4 (mu/m)^3 / n^3, in units of m c^2: the scale of every radiative term."""
    return alpha / math.pi * z_alpha ** 4 * ratio ** 3 / n ** 3


def binding(inputs, ctx, n, l, j):
    """(binding energy, its uncertainty) of the level (n, l, j) in units of m_e c^2."""
    alpha = ctx.constants["alpha"]
    z_alpha = inputs["nuclear_charge"] * alpha
    ratio = reduced_mass_ratio(inputs, ctx)
    n, l = round(n), round(l)
    free = dirac_binding(z_alpha, n, j)
    # (M + m) - sqrt(M^2 + m^2 + 2 M m f) in units of m, written without cancellation; 1 - ratio = m / (M + m)
    value = 2.0 * ratio * free / (1.0 + math.sqrt(1.0 - 2.0 * ratio * (1.0 - ratio) * free))
    unit = fluctuation_unit(z_alpha, alpha, n, ratio)
    if l == 0:
        # P9.  Left out: polarization of the medium and the shaking of the intrinsic rotation, each a
        # pure number of order one half times the unit (no logarithm).
        value -= 4.0 / 3.0 * unit * fluctuations.log_frequency_ratio(z_alpha, n, ratio)
        value -= 2.0 / 3.0 * z_alpha ** 4 * ratio ** 3 / n ** 3 * nuclear_radius(inputs, ctx) ** 2
        sigma = unit / 2.0
    else:
        # the fluctuation also shakes the intrinsic rotation: alpha / 2 pi of the spin-orbit energy, not computed
        sigma = unit / (4.0 * l * (l + 1))
    # two-body terms beyond the invariant mass (retardation), of order (Z alpha)^5 m/M, not computed
    sigma = math.hypot(sigma, z_alpha ** 5 * ratio * (1.0 - ratio) / n ** 3)
    return value, sigma


def rest_energy(ctx):
    return ctx.constants["m_e"] * ctx.constants["c"] ** 2


@observable("atom.level_energy")
def level_energy(inputs, ctx):
    upper, sigma_upper = binding(inputs, ctx, inputs["n"], inputs["l"], inputs["j"])
    lower, sigma_lower = binding(inputs, ctx, inputs["ref_n"], inputs["ref_l"], inputs["ref_j"])
    per_cm = rest_energy(ctx) / (ctx.constants["h"] * ctx.constants["c"]) / 100.0
    return ({"energy_cm1": (lower - upper) * per_cm},
            {"sigma": {"energy_cm1": math.hypot(sigma_upper, sigma_lower) * per_cm}})


@observable("atom.ionization_energy")
def ionization_energy(inputs, ctx):
    electrons = round(inputs["electrons"])
    in_ev = rest_energy(ctx) / ctx.constants["eV"]
    if electrons == 1:
        value, sigma = binding(inputs, ctx, inputs["n"], inputs["l"], inputs["j"])
    elif electrons == 2:
        alpha = ctx.constants["alpha"]
        try:
            hartree, sigma_hartree = twoelectron.removal_energy(
                inputs["nuclear_charge"], round(inputs["n"]), round(inputs["l"]), round(inputs["multiplicity"]))
        except ValueError as reason:
            raise Abstain(str(reason))
        ratio = reduced_mass_ratio(inputs, ctx)
        value = ratio * alpha ** 2 * hartree
        # left out: relativity and fluctuations, (Z alpha)^2 of the energy; the correlated motion of the nucleus, m/M
        relative = math.hypot((inputs["nuclear_charge"] * alpha) ** 2, 1.0 - ratio)
        sigma = math.hypot(alpha ** 2 * sigma_hartree, relative * value)
    else:
        raise Abstain("flows of three or more excitations are not computed")
    return {"ionization_energy_ev": value * in_ev}, {"sigma": {"ionization_energy_ev": sigma * in_ev}}
