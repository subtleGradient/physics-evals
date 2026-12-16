"""P8-P10, all three postulated: one- and two-electron atoms by textbook quantum mechanics at low order.

None of this follows from P1-P7.  It is the status quo's calculation stopped at a lower order and
written again in this theory's files; no answer here can differ from QED's except by omission.

P8 (postulated): Dirac's equation for one electron.  The Madelung form of Schroedinger's equation is a
Korteweg fluid with capillarity hbar^2/(4 m^2 rho), which is why a second-gradient model adopts it, but
the relativistic equation with spin is Dirac's and is taken as such (Takabayasi's hydrodynamic variables
are a rewriting of it).  Levels around a Coulomb centre (Gordon, Darwin 1928):

    E(n, j) = m c^2 f(n, j),   f = [1 + (Z alpha)^2 / (n - k + sqrt(k^2 - (Z alpha)^2))^2]^(-1/2),  k = j + 1/2.

The nucleus moves.  The rest energy of the pair is taken as the invariant mass of two bodies whose
relative motion has the energy factor f,

    E = sqrt(M^2 + m^2 + 2 M m f) c^2,

which to first order in the binding is the reduced-mass rule, binding = mu c^2 (1 - f), and
contains the leading relativistic recoil -mu^2 c^2 (1 - f)^2 / 2(M + m) (Brezin, Itzykson and
Zinn-Justin 1970; Todorov 1971; a known result, adopted).  The nucleus has a size: an s state sees the
charge spread over the given rms radius r_N, which binds it less by
(2/3) (Z alpha)^4 mu c^2 (mu r_N c / hbar)^2 / n^3.

P9 (postulated): the electromagnetic field, with coupling alpha, and its zero-point motion.  The field is
an additional field, not a mode of the medium (the medium's own transverse modes are gravitational and
would couple with G m^2 / hbar c, forty-odd orders of magnitude weaker).  Each mode carries hbar omega / 2
and shakes the electron through <dr^2> = (2 alpha / pi) (hbar / m c)^2 ln(omega_max / omega_min)
(Welton 1948), which smears the Coulomb potential, dE = <dr^2> <laplacian V> / 6:

    dE(n, l = 0) = (4 / 3) (alpha / pi) (Z alpha)^4 mu c^2 (mu / m)^2 / n^3 * ln(omega_max / omega_min),

zero for l > 0.  The lower cutoff is computed (fluctuations.py: Bethe's mean excitation energy).  The
upper cutoff is CHOSEN: omega_max = m c^2 / hbar, Bethe's choice of 1947; the argument fixes it only to
a factor of order one, and a factor 2 moves the shift by (4/3) ln 2 of the unit alpha (Z alpha)^4 mu c^2 / (pi n^3).  That
freedom, which is intrinsic to P9, is the stated uncertainty of an s level, and the only one.  What
P8 and P9 do not contain (vacuum polarization, the anomalous magnetic moment, retardation recoil: all
QED's) is not covered by any stated uncertainty: where it matters the answer is simply wrong by it.

P10 (postulated): two electrons, see twoelectron.py.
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
        raise Abstain("Z alpha exceeds j + 1/2: no bound state around a point charge")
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
    sigma = 0.0
    if l == 0:
        # P9.  The stated uncertainty is what P9 itself leaves open and nothing else: its upper cutoff is fixed
        # only to a factor of about 2, i.e. (4/3) ln 2 of the unit.  What P8-P9 do not contain (vacuum
        # polarization, the anomalous moment, retardation recoil: QED's) is NOT covered by it.
        value -= 4.0 / 3.0 * unit * fluctuations.log_frequency_ratio(z_alpha, n, ratio)
        value -= 2.0 / 3.0 * z_alpha ** 4 * ratio ** 3 / n ** 3 * nuclear_radius(inputs, ctx) ** 2
        sigma = 4.0 / 3.0 * math.log(2.0) * unit
    return value, sigma


def rest_energy(ctx):
    return ctx.constants["m_e"] * ctx.constants["c"] ** 2


@observable("atom.level_energy")
def level_energy(inputs, ctx):
    upper, sigma_upper = binding(inputs, ctx, inputs["n"], inputs["l"], inputs["j"])
    lower, sigma_lower = binding(inputs, ctx, inputs["ref_n"], inputs["ref_l"], inputs["ref_j"])
    per_cm = rest_energy(ctx) / (ctx.constants["h"] * ctx.constants["c"]) / 100.0
    # the cutoff freedom of P9 is one factor common to both levels: the uncertainties subtract, like the shifts
    return ({"energy_cm1": (lower - upper) * per_cm},
            {"sigma": {"energy_cm1": abs(sigma_lower - sigma_upper) * per_cm}})


@observable("atom.ionization_energy")
def ionization_energy(inputs, ctx):
    electrons = round(inputs["electrons"])
    in_ev = rest_energy(ctx) / ctx.constants["eV"]
    if electrons == 1:
        value, sigma = binding(inputs, ctx, inputs["n"], inputs["l"], inputs["j"])
    elif electrons == 2:
        alpha = ctx.constants["alpha"]
        try:
            hartree, sigma_hartree, momenta = twoelectron.removal_energy(
                inputs["nuclear_charge"], round(inputs["n"]), round(inputs["l"]), round(inputs["multiplicity"]))
        except ValueError as reason:
            raise Abstain(str(reason))
        ratio = reduced_mass_ratio(inputs, ctx)
        # P10 is non-relativistic.  Relativistic (Breit-Pauli) and radiative terms, (Z alpha)^2 of the energy, are
        # not in the postulate: they are neither computed nor covered by the stated uncertainty, which holds only
        # what P10's own content leaves uncomputed here (basis size, the order of perturbation theory, and the
        # correlated motion of the nucleus where the method does not give it).
        relative = 0.0
        if momenta is None:
            relative = 1.0 - ratio                            # correlated motion of the nucleus not computed by this method
        else:
            hartree -= (1.0 - ratio) * momenta                # correlated motion of the nucleus: (mu / M) <p1.p2>
        value = ratio * alpha ** 2 * hartree
        sigma = math.hypot(alpha ** 2 * sigma_hartree, relative * value)
    else:
        raise Abstain("flows of three or more excitations are not computed")
    return {"ionization_energy_ev": value * in_ev}, {"sigma": {"ionization_energy_ev": sigma * in_ev}}
