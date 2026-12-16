"""Alpha-decay half-lives and single-particle magnetic moments in the status quo (added by pk-nuclear2).

ALPHA DECAY (evals/nuclear/alpha-decay-half-lives).  The textbook calculation, Gamow 1928 and Gurney and Condon
1928: the alpha particle exists inside the nucleus, strikes the barrier v / 2R times a second and crosses it
with the WKB probability exp(-2G),

    G = (1/hbar) * integral from R to b of sqrt(2 m (V(r) - Q)) dr,     V(r) = 2 Z_d e^2 / (4 pi epsilon_0 r),
    b = 2 Z_d e^2 / (4 pi epsilon_0 Q),
    G = (sqrt(2 m Q) b / hbar) * (arccos(sqrt(x)) - sqrt(x (1 - x))),     x = R / b,
    (sqrt(2 m Q) b / hbar = 2 * [2 Z_d e^2 / (4 pi epsilon_0)] / (hbar v); for R -> 0, 2G = 2 pi * 2 Z_d alpha c / v)

with m the reduced mass, v = sqrt(2 Q / m) and T = ln 2 / ((v / 2R) exp(-2G)).  The integral is exact for a
Coulomb barrier that ends at R.

The radius rule (the one approximation that matters: a change of R by 1 fm changes T by a factor of about
fifty) uses no number adjusted to alpha decay.  R is the distance at which two uniformly charged spheres
touch: R = sqrt(5/3) (r_d + r_alpha), with r_d the rms charge radius of the daughter from this theory's own
fitted formula (modules/nuclear.py, fitted to nuclear/charge-radii) and r_alpha the measured rms charge
radius of 4He.  sqrt(5/3) turns the rms radius of a uniform sphere into its edge.

Not computed: the probability that an alpha particle is formed at the surface (taken as 1), the nuclear part
of the potential and its diffuse edge, deformation, decays to excited states of the daughter, the screening
by the atom's electrons (the input Q is the atomic mass difference and is used as it is), the binding
energy in the daughter's mass (A_d atomic mass units are used).  The stated uncertainty is the change of the
answer when R moves by the stated error of the radius formula; it covers the radius rule and nothing else.

MAGNETIC MOMENTS (evals/nuclear/magnetic-moments-odd-a).  The single-particle value (Schmidt 1937): the
moment of an odd-A nucleus is that of its one unpaired nucleon in an orbit of angular momentum l, with
j = J.  J and the parity fix l (l = J - 1/2 or J + 1/2, whichever has parity (-1)^l).  With g_l = 1 for a
proton and 0 for a neutron, and g_s the measured g-factor of the free nucleon,

    j = l + 1/2:   mu = g_l (j - 1/2) + g_s / 2
    j = l - 1/2:   mu = (j / (j + 1)) (g_l (j + 3/2) - g_s / 2)            (nuclear magnetons)

Not computed: everything else a nucleus does (mixing of configurations, core polarization, currents between
nucleons, deformation).  What that leaves out cannot be estimated inside the single-particle picture, so no
uncertainty is stated and the strict verdict stands as it falls.
"""
import math
import sys

from pe_theory import Abstain, observable


def parameter(ctx, name):
    return ctx.parameters["nucdecay_" + name]


def touching_radius_fm(z_daughter, n_daughter, ctx):
    """(R, its error) in fm: edge of the daughter plus edge of the alpha particle, both as uniform spheres."""
    # modules/nuclear.py as loaded by this row, or as borrowed by a part of the status quo (pe_theory.borrow)
    nuclear = sys.modules.get("theory_module_nuclear") or sys.modules.get("borrowed_status_quo_nuclear")
    if nuclear is None:
        raise Abstain("the charge-radius formula (modules/nuclear.py) is not part of this row")
    outputs, extras = nuclear.charge_radius({"Z": z_daughter, "N": n_daughter}, ctx)
    edge = math.sqrt(5.0 / 3.0)
    radius = edge * (outputs["charge_radius_fm"] + parameter(ctx, "alpha_rms_radius_fm"))
    return radius, edge * extras["sigma"]["charge_radius_fm"]


def log10_half_life(z_daughter, a_daughter, q_mev, radius_fm, ctx):
    """log10 of ln 2 / ((v / 2R) exp(-2G)) in seconds, for a Coulomb barrier that ends at radius_fm."""
    c = ctx.constants
    energy = q_mev * 1.0e6 * c["eV"]
    mass_alpha, mass_daughter = parameter(ctx, "alpha_mass_u") * c["m_u"], a_daughter * c["m_u"]
    reduced = mass_alpha * mass_daughter / (mass_alpha + mass_daughter)
    speed = math.sqrt(2.0 * energy / reduced)
    coulomb = 2.0 * z_daughter * c["e"] ** 2 / (4.0 * math.pi * c["epsilon_0"])        # V(r) r, in J m
    radius = radius_fm * 1.0e-15
    x = radius * energy / coulomb                                                      # R / b
    if x >= 1.0:
        raise Abstain("the decay energy is above the Coulomb barrier at the touching radius: no tunnelling, not a decay with a half-life")
    gamow = 2.0 * coulomb / (c["hbar"] * speed) * (math.acos(math.sqrt(x)) - math.sqrt(x * (1.0 - x)))      # sqrt(2 m Q) b / hbar = 2 k / (hbar v)
    return math.log10(math.log(2.0) * 2.0 * radius / speed) + 2.0 * gamow / math.log(10.0)


@observable("nucleus.alpha_half_life")
def alpha_half_life(inputs, ctx):
    z, n, q_mev = inputs["Z"], inputs["N"], inputs["Q_alpha_MeV"]
    if q_mev <= 0:
        raise Abstain("no energy is released: the decay does not happen")
    radius, radius_error = touching_radius_fm(z - 2, n - 2, ctx)
    value = log10_half_life(z - 2, z + n - 4, q_mev, radius, ctx)
    shifted = [log10_half_life(z - 2, z + n - 4, q_mev, radius + sign * radius_error, ctx) for sign in (-1.0, 1.0)]
    return {"log10_alpha_half_life_s": value}, {"sigma": {"log10_alpha_half_life_s": abs(shifted[1] - shifted[0]) / 2.0}}


def schmidt_moment(spin, parity, g_orbital, g_spin):
    """Moment in nuclear magnetons of one nucleon with total angular momentum 'spin' in the orbit that J and parity select."""
    lower = round(spin - 0.5)                                   # the l of the case j = l + 1/2
    if (1 if lower % 2 == 0 else -1) == parity:
        return g_orbital * lower + g_spin / 2.0
    return spin / (spin + 1.0) * (g_orbital * (spin + 1.5) - g_spin / 2.0)


@observable("nucleus.magnetic_moment")
def magnetic_moment(inputs, ctx):
    z, n = inputs["Z"], inputs["N"]
    if (z + n) % 2 == 0:
        raise Abstain("an even number of nucleons: no single unpaired nucleon, and the single-particle value does not apply")
    if z % 2:
        return {"magnetic_moment_nm": schmidt_moment(inputs["J"], inputs["parity"], 1.0, parameter(ctx, "g_proton"))}
    return {"magnetic_moment_nm": schmidt_moment(inputs["J"], inputs["parity"], 0.0, parameter(ctx, "g_neutron"))}
